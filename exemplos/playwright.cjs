/** Inspeciona uma página local de ensaio e pede o veredito à CLI Python. */
const { chromium } = require('playwright');
const { spawnSync } = require('node:child_process');

async function main() {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.setContent('<html><head><title>Conta de teste</title></head>'
      + '<body><main>Total R$ 20,00 <button>Continuar</button></main></body></html>');
    const alvo = page.getByRole('button', { name: 'Continuar', exact: true });
    const ocorrencias = await alvo.count();
    const acao = {
      pedido: 'Continuar',
      elemento: ocorrencias === 1 ? await alvo.innerText() : '',
      ocorrencias,
      texto_tela: await page.locator('main').innerText(),
      tela: await page.title(),
      tela_esperada: 'Conta de teste',
      passo_anterior: 'primeiro',
    };
    const resultado = spawnSync('python3', ['-m', 'portao', 'conferir', '-'], {
      input: JSON.stringify(acao),
      encoding: 'utf8',
    });
    if (resultado.error) throw resultado.error;
    if (![0, 1, 3].includes(resultado.status)) throw new Error(resultado.stderr);
    console.log(resultado.stdout.trim());
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
