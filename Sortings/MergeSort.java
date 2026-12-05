class Solution {
    public int[] mergeSort(int[] nums) {
        int lb=0;
        int ub=nums.length-1;
        merge_sort(nums,lb,ub);
        return nums;
    }
    public void merge_sort(int[] nums , int lb ,int ub){
            if(lb<ub)
            {
                int mid=(lb+ub)/2;
                merge_sort(nums , lb , mid);
                merge_sort(nums , mid+1 ,ub);
                merge(nums , lb , mid , ub);
            }
    }
    public void merge(int[] nums,int lb,int mid,int ub){
        int i=lb;
        int j = mid+1;
        int k = lb;
        int[] b=new int[nums.length];
        while(i <= mid && j <= ub){
            if(nums[i] <= nums[j])
            {
                b[k]=nums[i];
                i++;
                k++;
            }
            else{
                b[k]=nums[j];
                j++;
                k++;
            }
        }
        while( i <= mid)
        {
            b[k]=nums[i];
            i++;
            k++;
        }
        while(j <= ub){
            b[k]=nums[j];
            j++;
            k++;
        }
        for(i=lb;i<=ub;i++)
        {
            nums[i]=b[i];
        }
    }
}