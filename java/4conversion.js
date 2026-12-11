let score = '33'
console.log(typeof score);
console.log(typeof{score});
console.log(typeof(score));
let valueinnumber = Number(score)
console.log(typeof valueinnumber);
console.log(valueinnumber);
/* in number conversion from string to number it will change it 
to number even though the value can't be changed in 
to the number example is below*/ 
console.log(typeof valueinnumber);
console.log(valueinnumber);
let score1 = '33abc'
let valueinnumber2 = Number(score1)
console.log(typeof valueinnumber2);
console.log(valueinnumber2);
// nan means not a number
// null value ka number conversion ho ka toh ans 0 hoga 
// undefined value ka number conversion ho ka toh ans nan hoga 
// for boolean true =1 ,false =0
// for string consist of  cahracter not convertable in numeric it will give nan

let isloggedin = 1
let booleanisloggedin= Boolean(isloggedin)
console.log(booleanisloggedin);
// 1=> true,0=> false
// "" => false
//"hitesh" =>true
let number = 33
let stringnumber = String(number)
console.log(stringnumber);
console.log(typeof stringnumber);
