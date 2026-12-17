import fs from 'node:fs';
import path from 'node:path';
import https from 'node:https';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const assets = [
  {
    name: 'Apache ECharts 6.1.0',
    url: 'https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js',
    output: 'vendor/echarts/echarts.min.js',
  },
  {
    name: 'Chart.js 4.5.1',
    url: 'https://cdn.jsdelivr.net/npm/chart.js@4.5.1/dist/chart.umd.min.js',
    output: 'vendor/chartjs/chart.umd.min.js',
  },
];

function download(url, output, redirects = 0) {
  return new Promise((resolve, reject) => {
    if (redirects > 5) return reject(new Error(`too many redirects: ${url}`));
    const req = https.get(url, { headers: { 'User-Agent': 'lieflat-charts-fetch-vendor/2.0' } }, res => {
      if ([301, 302, 303, 307, 308].includes(res.statusCode) && res.headers.location) {
        res.resume();
        return resolve(download(new URL(res.headers.location, url).toString(), output, redirects + 1));
      }
      if (res.statusCode !== 200) {
        res.resume();
        return reject(new Error(`${url}: HTTP ${res.statusCode}`));
      }
      fs.mkdirSync(path.dirname(output), { recursive: true });
      const tmp = `${output}.tmp`;
      const stream = fs.createWriteStream(tmp);
      res.pipe(stream);
      stream.on('finish', () => {
        stream.close();
        fs.renameSync(tmp, output);
        resolve();
      });
      stream.on('error', reject);
    });
    req.setTimeout(30000, () => req.destroy(new Error(`timeout: ${url}`)));
    req.on('error', reject);
  });
}

for (const asset of assets) {
  const output = path.join(root, asset.output);
  process.stdout.write(`fetch ${asset.name} ... `);
  try {
    await download(asset.url, output);
    console.log(`${fs.statSync(output).size} bytes`);
  } catch (error) {
    console.error(`failed\n${error.message}`);
    process.exitCode = 1;
  }
}
