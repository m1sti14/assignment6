**Part D**

i: The largest difference between the two is 1.4E-14, which tells me that they work the exact same, as this difference is so small that it can likely be attributed to floating-point error.

ii: `np.gradient` uses forward-differencing and backward-differencing at each edge to find the values at those edges. The difference between the analytic derivative and `np.gradient` is significantly larger on the edge. This error most likely comes from the fact that forward and backward differencing only use one point other than the point being calculated to find the approximation, while central differencing uses two points other than the point being calculated. This results in more accuracy, as central differencing is comparing the rate of change on both sides of the point being calculated.

**Part E** 

The direction of the arrows points in the direction of positive change in the contours, more specifically pointing towards the largest value on the contour plot.