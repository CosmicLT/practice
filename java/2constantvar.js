const  accountID = 144553
let accountemail ="kk@google.com"
var accountPassword ="123456"
accountcity ="jaipur"
let accountstate;// if let state without any value it wil show undefined
// varriable can be declar 2 ways let ya var 
// constant can be declare by const
/*pefer not to use var as it has issue in 
 block and functional scope matlab ki ye 
  { } wale jo scope ya aur jo bhi scope hote hai unko
  nahi manta agar change hua toh sab var declare same 
  variable mai hoga */ 
  // u can declare without above 3 method
// const can't be changed 
// accountId = 2 is not allowwed 
accountemail ="k2@google.com"
accountPassword ="13452"
accountcity ="delhi"
console.log(accountID);//only print one variable at a time
console.table([accountID, accountemail,accountPassword,accountcity,accountstate ]) 
