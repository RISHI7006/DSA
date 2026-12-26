class Solution {
    public int maxProfit(int[] prices) {
        int minPrice=Integer.MAX_VALUE ;
        int maxProfit=0 ;
        int Profit=0;

        for(int price:prices){
            minPrice=Math.min(minPrice,price);
            Profit=price-minPrice;
            maxProfit=Math.max(maxProfit,Profit);
        }
        return maxProfit;
        
    }
}