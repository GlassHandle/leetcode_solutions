/**
 * @param {number} n
 * @return {number[]}
 */
var lexicalOrder = function(n) {
    var arr=[];
    for(var i=1;i<=n;i++){
        arr.push(i);
    }
    return arr.sort();
};