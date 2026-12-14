// Runnable examples for the lesson "Counting and Basic Frequency Problems".
// Run with: node examples.js
const assert = require('node:assert/strict');

// Example 1: count by loop, and by arithmetic.
function countDivisibleUpTo(limit, divisor) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % divisor === 0) {
      count += 1;
    }
  }
  return count;
}

function countDivisibleByFormula(limit, divisor) {
  return Math.floor(limit / divisor);
}

console.log('Example 1: multiples of 6 from 1 to 60 ->', countDivisibleUpTo(60, 6));
assert.equal(countDivisibleUpTo(60, 6), 10);
assert.equal(countDivisibleUpTo(59, 6), 9);
assert.equal(countDivisibleUpTo(0, 6), 0);
// The formula agrees with the loop for every limit we try.
for (let limit = 0; limit <= 100; limit += 1) {
  assert.equal(countDivisibleByFormula(limit, 6), countDivisibleUpTo(limit, 6));
}

// Example 2: one pass, several counters.
function summariseTraffic(log) {
  let cars = 0;
  let bikes = 0;
  let trucks = 0;
  let others = 0;

  for (let index = 0; index < log.length; index += 1) {
    const vehicle = log[index];
    if (vehicle === 'c') {
      cars += 1;
    } else if (vehicle === 'b') {
      bikes += 1;
    } else if (vehicle === 't') {
      trucks += 1;
    } else {
      others += 1;
    }
  }
  return [cars, bikes, trucks, others];
}

function busiestVehicle(counts) {
  const names = ['car', 'bike', 'truck'];
  let bestIndex = 0;
  for (let index = 1; index < names.length; index += 1) {
    if (counts[index] > counts[bestIndex]) {
      bestIndex = index; // strict ">" keeps the earlier kind on a tie
    }
  }
  return names[bestIndex];
}

const trafficLog = 'ccbtcbxcct';
const trafficCounts = summariseTraffic(trafficLog);
console.log('Example 2: cars, bikes, trucks, others ->', trafficCounts.join(', '));
assert.deepEqual(trafficCounts, [5, 2, 2, 1]);
assert.equal(trafficCounts[0] + trafficCounts[1] + trafficCounts[2] + trafficCounts[3], trafficLog.length);
assert.equal(busiestVehicle(trafficCounts), 'car');
assert.equal(busiestVehicle([2, 5, 5]), 'bike');
assert.deepEqual(summariseTraffic(''), [0, 0, 0, 0]);

// Example 3: an array of counters. The slot is the face minus one.
function countDiceFaces(rolls) {
  const counts = [0, 0, 0, 0, 0, 0];
  for (let index = 0; index < rolls.length; index += 1) {
    counts[rolls[index] - 1] += 1;
  }
  return counts;
}

function slotOfLargest(counts) {
  let bestSlot = 0;
  for (let slot = 1; slot < counts.length; slot += 1) {
    if (counts[slot] > counts[bestSlot]) {
      bestSlot = slot;
    }
  }
  return bestSlot;
}

function slotOfSmallest(counts) {
  let bestSlot = 0;
  for (let slot = 1; slot < counts.length; slot += 1) {
    if (counts[slot] < counts[bestSlot]) {
      bestSlot = slot;
    }
  }
  return bestSlot;
}

const rolls = [4, 2, 6, 4, 1, 6, 4, 3, 6, 4, 2, 6];
const faceCounts = countDiceFaces(rolls);
console.log('Example 3: counts per face ->', faceCounts.join(' '));
assert.deepEqual(faceCounts, [1, 2, 1, 4, 0, 4]);
assert.equal(slotOfLargest(faceCounts) + 1, 4); // faces 4 and 6 tie, the earlier wins
assert.equal(slotOfSmallest(faceCounts) + 1, 5); // face 5 never appeared

// Example 4: counting pairs. The inner loop starts after the outer one.
function countEvenSumPairs(numbers) {
  let evenPairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if ((numbers[first] + numbers[second]) % 2 === 0) {
        evenPairs += 1;
      }
    }
  }
  return evenPairs;
}

console.log('Example 4: even-sum pairs in [3, 4, 7, 10] ->', countEvenSumPairs([3, 4, 7, 10]));
assert.equal(countEvenSumPairs([3, 4, 7, 10]), 2);
assert.equal(countEvenSumPairs([2, 4, 6]), 3);
assert.equal(countEvenSumPairs([5]), 0);
assert.equal(countEvenSumPairs([]), 0);

// Example 5: counting combinations. One loop per independent choice.
function countThreeLetterCodes(letters) {
  let codes = 0;
  for (let first = 0; first < letters.length; first += 1) {
    for (let second = 0; second < letters.length; second += 1) {
      for (let third = 0; third < letters.length; third += 1) {
        if (first !== second && first !== third && second !== third) {
          codes += 1;
        }
      }
    }
  }
  return codes;
}

console.log('Example 5: codes from ABCD ->', countThreeLetterCodes('ABCD'));
assert.equal(countThreeLetterCodes('ABCD'), 4 * 3 * 2); // the product rule
assert.equal(countThreeLetterCodes('ABC'), 6);
assert.equal(countThreeLetterCodes('AB'), 0);

console.log('examples.js: all checks passed');
