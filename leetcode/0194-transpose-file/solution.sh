tot=$(head -n 1 file.txt | wc -w)
arr=($(tr '\n' ' ' < file.txt))
i=0
while [ $i -lt $tot ]
do
    j=$i
    first=1
    while [ $j -lt ${#arr[@]} ]
    do
        if [ $first -eq 1 ]
        then
            printf "%s" "${arr[$j]}"
            first=0
        else
            printf " %s" "${arr[$j]}"
        fi
        j=$((j + tot))
    done
    printf "\n"
    i=$((i + 1))
done