// Conditional Statements: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an idea from lesson.md. Every `assert.equal(actual, expected)` line is a
// claim the lesson makes: it stays silent when the claim is true and stops the program with an
// error when it is false. Nothing in this file needs input from you.

const assert = require('node:assert/strict');

console.log('=== 1. if / else: exactly one of two blocks runs ===');

function shippingMessage(orderTotal) {
  if (orderTotal >= 50) {
    return 'Free shipping';
  } else {
    return 'Shipping costs 5';
  }
}

// Test on BOTH sides of the boundary: 49 and 50. The >= includes 50 itself.
assert.equal(shippingMessage(49), 'Shipping costs 5');
assert.equal(shippingMessage(50), 'Free shipping');
console.log('49 ->', shippingMessage(49));
console.log('50 ->', shippingMessage(50));

console.log('');
console.log('=== 2. else-if chain: the first yes wins ===');

function letterGrade(score) {
  if (score >= 90) {
    return 'A';
  } else if (score >= 80) {
    return 'B';
  } else if (score >= 70) {
    return 'C';
  } else if (score >= 60) {
    return 'D';
  } else {
    return 'F';
  }
}

// 85 also passes >= 70 and >= 60, but the chain stops at >= 80.
assert.equal(letterGrade(85), 'B');
assert.equal(letterGrade(90), 'A');
assert.equal(letterGrade(89), 'B');
assert.equal(letterGrade(59), 'F');
console.log('85 ->', letterGrade(85), '| 89 ->', letterGrade(89), '| 90 ->', letterGrade(90));

console.log('');
console.log('=== 3. Combining conditions with && || ! ===');

function isLeapYear(year) {
  const dividesBy4 = year % 4 === 0;
  const dividesBy100 = year % 100 === 0;
  const dividesBy400 = year % 400 === 0;
  // && is worked out before ||, and the parentheses make that visible.
  if ((dividesBy4 && !dividesBy100) || dividesBy400) {
    return true;
  }
  return false;
}

assert.equal(isLeapYear(2024), true);
assert.equal(isLeapYear(1900), false); // by 4 and by 100, but not by 400
assert.equal(isLeapYear(2000), true); // rescued by 400
assert.equal(isLeapYear(2023), false);
console.log('Leap years among 1900, 2000, 2023, 2024:', isLeapYear(1900), isLeapYear(2000), isLeapYear(2023), isLeapYear(2024));

console.log('');
console.log('=== 4. Guard clauses keep the main path flat ===');

function ticketMessage(age) {
  if (age < 0) {
    return 'Invalid age'; // the guard: bad input leaves immediately
  }
  if (age < 5) {
    return 'Free ticket';
  }
  if (age < 18) {
    return 'Child ticket: 8';
  }
  if (age < 65) {
    return 'Adult ticket: 15';
  }
  return 'Senior ticket: 10';
}

assert.equal(ticketMessage(-1), 'Invalid age');
assert.equal(ticketMessage(0), 'Free ticket');
assert.equal(ticketMessage(4), 'Free ticket');
assert.equal(ticketMessage(5), 'Child ticket: 8');
assert.equal(ticketMessage(18), 'Adult ticket: 15');
assert.equal(ticketMessage(65), 'Senior ticket: 10');
console.log('Age 17:', ticketMessage(17), '| age 18:', ticketMessage(18));

console.log('');
console.log('=== 5. switch: exact matches, stacked cases, default ===');

function dayType(dayNumber) {
  switch (dayNumber) {
    case 6:
    case 7:
      return 'weekend'; // case 6 has no lines of its own and slides into case 7
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
      return 'weekday';
    default:
      return 'not a day number';
  }
}

assert.equal(dayType(6), 'weekend');
assert.equal(dayType(7), 'weekend');
assert.equal(dayType(1), 'weekday');
assert.equal(dayType('6'), 'not a day number'); // switch compares with ===, so '6' is not 6
console.log('Day 7 is a', dayType(7), '| day 3 is a', dayType(3), '| day 9 is', dayType(9));

console.log('');
console.log('=== 6. The conditional (ternary) operator chooses a value ===');

function cartLabel(count) {
  return `${count} ${count === 1 ? 'item' : 'items'}`;
}

assert.equal(cartLabel(1), '1 item');
assert.equal(cartLabel(3), '3 items');
assert.equal(cartLabel(0), '0 items');
console.log(cartLabel(1), '|', cartLabel(3), '|', cartLabel(0));

console.log('');
console.log('=== 7. Truthiness and its traps ===');

function describe(value) {
  if (value) {
    return 'truthy';
  }
  return 'falsy';
}

assert.equal(describe(0), 'falsy');
assert.equal(describe(''), 'falsy');
assert.equal(describe(NaN), 'falsy');
assert.equal(describe(' '), 'truthy'); // a single space is not empty text
assert.equal(describe('0'), 'truthy'); // the TEXT '0' is not the number 0
assert.equal(describe(-1), 'truthy');
console.log('0:', describe(0), '| empty text:', describe(''), '| one space:', describe(' '), "| '0':", describe('0'));

console.log('');
console.log('All examples ran and every claim held.');
