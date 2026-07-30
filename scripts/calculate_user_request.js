const { MatbaafixPricingEngine } = require('./matbaafix_pricing_calculator');
const engine = new MatbaafixPricingEngine();

const params = {
  ebat: '2',
  adet: '1000',
  kapak: '2',
  kapakkagit: '1',
  kapakgramaj: '250',
  kapak5renk: '0',
  kapakicbaski: '0',
  kapakselefon: '1',
  kapaklak: '0',
  yapraksayisi: '50',
  kagitcinsi: '1',
  kagitgramaj: '70',
  baskirengi: '1',
  baskitipi: '1',
  cilttipi: '1'
};

async function run() {
  try {
    const offlineResult = engine.calculate('10', params);
    console.log("=============================================================");
    console.log("OFFLINE CALCULATOR RESULT (Scaling Model fallback)");
    console.log("=============================================================");
    for (const [k, v] of Object.entries(offlineResult.components)) {
      console.log(`  - ${k.padEnd(25)}: ${v.toFixed(2).padStart(10)} TL`);
    }
    console.log(`Subtotal: ${offlineResult.subtotal.toFixed(2)} TL`);
    console.log(`Nakit   : ${offlineResult.nakit_tutar.toFixed(2)} ₺`);
    console.log(`Credit  : ${offlineResult.kkarti_tutar.toFixed(2)} ₺`);

    console.log("\n" + "=".repeat(61));
    console.log("ONLINE CALCULATOR RESULT (Live Matbaafix Query)");
    console.log("=".repeat(61));
    const onlineResult = await engine.calculateOnline('10', params);
    for (const [k, v] of Object.entries(onlineResult.components)) {
      console.log(`  - ${k.padEnd(25)}: ${v.toFixed(2).padStart(10)} TL`);
    }
    console.log(`Subtotal: ${onlineResult.subtotal.toFixed(2)} TL`);
    console.log(`Nakit   : ${onlineResult.nakit_tutar.toFixed(2)} ₺`);
    console.log(`Credit  : ${onlineResult.kkarti_tutar.toFixed(2)} ₺`);
    console.log("=============================================================");
  } catch (err) {
    console.error("Calculation Error:", err.message);
  }
}

run();
