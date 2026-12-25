import { execFile, execFileSync } from 'node:child_process';
import path from 'node:path';
import type { Connect } from 'vite';
import { calculationResult } from './data';

type Drivers = Record<string, string[]>;
export function validInput(input: unknown, drivers: Drivers) {
  if (!input || typeof input !== 'object') return false;
  const { code, scenario, choice, change } = input as Record<string, unknown>;
  if (
    typeof code !== 'string' ||
    typeof scenario !== 'string' ||
    !['Bear', 'Base', 'Bull'].includes(scenario)
  )
    return false;
  const key = /^[BDEF] SK-(80|100)$/.test(code)
    ? 'nickel'
    : /^(PRD|OPS)-[0-9]{2}$/.test(code)
      ? code
      : '';
  return (
    Object.hasOwn(drivers, key) &&
    typeof choice === 'number' &&
    Number.isInteger(choice) &&
    choice >= 0 &&
    choice < drivers[key].length &&
    typeof change === 'number' &&
    Number.isFinite(change) &&
    Math.abs(change) <= 20
  );
}

export function engine(python: string, horizon: string, nickel: string) {
  for (const [root, sha] of [
    [horizon, '43928444bcefc201a73a8232288c335cddfd416d'],
    [nickel, '54e4c9ebabdefbf0781ea2e9d0895a9481e1bc6c'],
  ]) {
    const git = (...args: string[]) =>
      execFileSync('git', ['-C', root, ...args], { encoding: 'utf8', windowsHide: true }).trim();
    if (git('rev-parse', 'HEAD') !== sha || git('status', '--porcelain'))
      throw new Error('Expected clean pinned DI-Lab source.');
  }
  const args = [
    '-I',
    '-B',
    '-X',
    'utf8',
    path.resolve('scripts/industry/calculate.py'),
    horizon,
    nickel,
  ];
  const drivers: Drivers = JSON.parse(
    execFileSync(python, [...args, 'options'], { encoding: 'utf8', windowsHide: true }),
  );
  if (Object.keys(drivers).length !== 81) throw new Error('Incomplete DI-Lab inputs.');
  let busy = false;
  const middleware: Connect.NextHandleFunction = async (req, res, next) => {
    if (req.url !== '/industry-data/calculate') return next();
    res.setHeader('Cache-Control', 'no-store');
    const host = req.headers.host ?? '';
    if (
      req.method !== 'POST' ||
      !/^127\.0\.0\.1:\d+$/.test(host) ||
      req.headers.origin !== 'http://' + host ||
      req.headers['content-type'] !== 'application/json'
    ) {
      res.writeHead(403).end();
      return;
    }
    try {
      let body = '';
      for await (const chunk of req) {
        body += chunk;
        if (body.length > 512) {
          res.writeHead(413).end();
          return;
        }
      }
      const input = JSON.parse(body);
      if (!validInput(input, drivers)) throw new Error();
      if (busy) {
        res.writeHead(429).end();
        return;
      }
      busy = true;
      try {
        const worker = execFile(
          python,
          args,
          { windowsHide: true, timeout: 180000, maxBuffer: 12 * 1024 * 1024, encoding: 'utf8' },
          (err, stdout) => {
            busy = false;
            if (res.destroyed) return;
            try {
              if (err) throw err;
              const result = calculationResult(input.code, input.scenario, JSON.parse(stdout));
              res.writeHead(200, { 'Content-Type': 'application/json' }).end(JSON.stringify(result));
            } catch {
              res.writeHead(422).end();
            }
          },
        );
        res.once('close', () => {
          if (!res.writableEnded) worker.kill();
        });
        worker.stdin?.on('error', () => worker.kill());
        worker.stdin?.end(JSON.stringify(input));
      } catch {
        busy = false;
        res.writeHead(500).end();
      }
    } catch {
      res.writeHead(400).end();
    }
  };
  return { drivers, middleware };
}
