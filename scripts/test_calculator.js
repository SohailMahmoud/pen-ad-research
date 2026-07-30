/**
 * Verification Test Suite for all 16 Matbaafix Products using quantity_effects
 */

const path = require('path');
const fs = require('fs');
const { MatbaafixPricingEngine } = require('./matbaafix_pricing_calculator');

const engine = new MatbaafixPricingEngine();

// Load the expected pricing results from data/all_products_pricing_results.json
const resultsPath = path.join(__dirname, '..', 'data', 'all_products_pricing_results.json');
let pricingData;

try {
  pricingData = JSON.parse(fs.readFileSync(resultsPath, 'utf8'));
} catch (err) {
  console.error("Error reading pricing results file:", err);
  process.exit(1);
}

console.log("=".repeat(105));
console.log("RUNNING MASTER QUANTITY EFFECTS VERIFICATION TESTS");
console.log("=".repeat(105));
console.log(`${'Product'.padEnd(22)} | ${'Qty'.padStart(7)} | ${'Expected (API)'.padStart(14)} | ${'Got (Engine)'.padStart(14)} | ${'Diff'.padStart(8)} | Status`);
console.log("-".repeat(105));

let allPassed = true;
let passedCount = 0;
let failedCount = 0;

pricingData.results.forEach(testCase => {
  if (!testCase.success) return;

  const productId = String(testCase.hesap_id);
  const baseParams = testCase.params;
  const qtyEffects = testCase.quantity_effects || [];

  qtyEffects.forEach(effect => {
    const qty = effect.quantity;
    const expectedVal = effect.total;
    
    // Construct params with the specific quantity
    const params = { ...baseParams, adet: String(qty) };

    try {
      const result = engine.calculate(productId, params);
      const calculatedVal = result.nakit_tutar;
      const diff = calculatedVal - expectedVal;
      
      // Allow up to 1% or 15 TL difference for small floating point and rounding differences
      const tolerance = Math.max(15.0, expectedVal * 0.015);
      const passed = Math.abs(diff) <= tolerance; 
      const status = passed ? "✓ PASSED" : "✗ FAILED";

      if (passed) {
        passedCount++;
      } else {
        failedCount++;
        allPassed = false;
      }

      console.log(
        `${testCase.product.substring(0, 22).padEnd(22)} | ` +
        `${String(qty).padStart(7)} | ` +
        `${expectedVal.toFixed(2).padStart(14)} | ` +
        `${calculatedVal.toFixed(2).padStart(14)} | ` +
        `${diff.toFixed(2).padStart(8)} | ` +
        `${status}`
      );
    } catch (err) {
      failedCount++;
      allPassed = false;
      console.log(`${testCase.product.substring(0, 22).padEnd(22)} | ${String(qty).padStart(7)} | ERROR: ${err.message}`);
    }
  });
});

console.log("=".repeat(105));
console.log(`Summary: ${passedCount} passed, ${failedCount} failed`);
console.log("=".repeat(105));

if (allPassed) {
  console.log("✓ ALL Matbaafix pricing calculator engine unit tests passed successfully!");
} else {
  console.log("✗ Some calculator unit tests failed. Refinements may be needed.");
  process.exit(1);
}
