def quickSort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)


        quickSort(arr,low,p-1)
        quickSort(arr,p+1,high)





def partition(arr,low,high):
  pivot=arr[high]
  i=low-1

  for j in range(low,high):
    if arr[j]<=pivot:
        i+=1
        arr[i],arr[j]=arr[j],arr[i]
  arr[i+1],arr[high]=arr[high],arr[i+1]

  return i+1



#main function
arr=[10,7,8,9,6,5]

quickSort(arr,0,len(arr)-1)

print(arr)