/*let value =3
let negvalue= -value
//console.log(negvalue);
//console.log(2+2);
//console.log(2-2);
//console.log(2*2);
//console.log(2**2);
//console.log(2/2);
//console.log(2%2);

let str1 ="hello"
let str2 =" kanishk"
let str3 = str1 + str2 // no sub only add
//console.log(str3);
//console.log("1" + 2);
//console.log(1 + "2");
//console.log("1" + "2");
//console.log("1" + 2 +2);
//console.log(1 + 2 + "2");
// use paranthese() for multiple operation in print 
// +true is alowed 
// true+ is not allowed
/* ****************************************************************************************************************************************************************
  compare*/

// console.log(2 > 1);
// console.log(2 >= 1);
// console.log(2 < 1);
// console.log(2 <= 1);
// console.log(2 == 1);
// console.log(2 != 1);
//console.log("2" > 1);
//console.log("02" > 1);
/*console.log(null > 0);
console.log(null == 0);
console.log(null >= 0);

console.log(undefined > 0);
console.log(undefined == 0);
console.log(undefined < 0);

// avoid null and undefined comparision
/* === strict check it not only check the value
 but also the datatype*/
//console.log("2" === 2);
// primitive stingf ,null,undefined ,number,bigint,symbol
/*const id= Symbol('123')
const aid= Symbol('123')
console.log(id === aid);
const bignumber = 13423528572527592n
// non primitive array ,objects ,functions
const heroes ={"nwefiw","2hduqeh","bdyeb"};
let obj={
    name: kanishk;
    age:23;
}
const myfunction = function(){
    console.log("hello world");
}
*/
/*const score = 400
console.log(score);
const balance = new Number(100)
console.log(balance);
console.log(balance.toString.length);
console.log(balance.toFixed(3));

console.log(Math.random());//in random value is btw 0 se 1
const min = 10
const max = 20
 console.log(Math.random()*(max - min +1));
*/// date 
/*let mydate = new Date()// current data 
let cdate = new Date(2023,3,23)
console.log(cdate);
 let d = new Date()
console.log(d.getMonth);

d.toLocaleString{'default',{
  weekday: "long",
}}
*/
//console.log(d);
//const arr = Array[ 1,2,3,4,5]
//arr.push(2) push a element

//arr.pop//pop last element
//arr.unshift(9)//add the element to array start
//arr.shift//remove shift element
//arr.includes //gives boolean value as a ans
//arr.indexof(1)//give position of value in bracket and if it doesnt exist then it gives -1
//arr.join()// convert the array into string
//const  myarr =  Array[ 0,1,2,3,4,5]
//const m= myarr.slice(1,3)
//const h= myarr.splice(1,3)
//console.log(m);
//  it doesnt effect the orginal array and doesnt take the element of last index
// for above m= 1,2, myarr= 0,1,2,3,4,5
//console.log(h);
// it include the last index value and remove all value from the orignal array
// h=1,2,3 myarr=0,4,5
// array take any value
const mheroes=["ironman","thor","hulk"]
const dcheroes=["batman","flash","superman"]
//mheroes.push(dcheroes)
// a array is form inside a array
//ex ['i','t','h'['b','f','s']]
//console.log(mheroes[3][1]);
// so 2d array syntax is required for accessing the dcheroes value in mheroes array
const allheroes = mheroes.concat(dcheroes)
//console.log(allheroes);
// merge it into 2 array in a new array
const allnheroes =[...mheroes,...allheroes]
//console.log(allnheroes);
const h= [1,2,[3,4],5,[6,[7,8,[9]]]]
const j=h.flat(Infinity)
console.log(j);
// for check isArray()
// form()
//console.log(Array.from({name:"kanishk"}))//interesting
//of 





