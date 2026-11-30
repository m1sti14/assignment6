import numpy as np
import matplotlib.pyplot as plt



class assignment6():
    def __init__(self):
        pass

    @staticmethod
    def temp(x,y):
        return 100*np.exp(-(x**2+y**2))

    def parta(self):
        self.x = np.arange(-3, 3.1, 0.1)
        self.y = np.arange(-3, 3.1, 0.1)
        self.gridx, self.gridy = np.meshgrid(self.x, self.y)
        self.z = self.temp(self.gridx, self.gridy)
        plot = plt.contourf(self.x,self.y,self.z)
        bar = plt.colorbar(plot)
        bar.set_label("Temperature (K)")
        plt.xlabel("Position (m)")
        plt.ylabel("Position (m)")
        plt.savefig("t_plate.png")
        plt.close()

    @staticmethod
    def central_difference(z):
        # Create grids with edges removed
        dtdx = np.empty_like(z)
        dtdx = np.delete(dtdx, [0,-1], axis = 1)
        dtdy = np.empty_like(z)
        dtdy = np.delete(dtdy, [0,-1], axis = 0)
        dtdx[:,:] = (1/0.1) * (0.5 * z[:,2:] - 0.5 * z[:,:-2])
        dtdy[:,:] = (1/0.1) * (0.5 * z[2:,:] - 0.5 * z[:-2,:])
        return dtdx, dtdy

    def partb(self):
        self.dtdx, self.dtdy = self.central_difference(self.z)

    def partc(self):
        self.npdtdy, self.npdtdx = np.gradient(self.z, 0.1)

    @staticmethod
    def analyticddx(x,y):
        dtdx = -200*x*np.exp(-(x**2+y**2))
        dtdy = -200*y*np.exp(-(x**2+y**2))
        return dtdx, dtdy

    def partd(self):
        # i
        self.analyticdtdx, self.analyticdtdy = self.analyticddx(self.gridx, self.gridy)
        loc0 = np.where((100 * self.y).astype(np.int32) == 0)[0]
        dtdx_plot = self.dtdx[loc0,:].ravel()
        npdtdx_plot = self.npdtdx[loc0,:].ravel()
        analyticdtdx_plot = self.analyticdtdx[loc0,:].ravel()
        plt.plot(self.x[1:-1],dtdx_plot, label = "central differencing", c="r")
        plt.plot(self.x,npdtdx_plot, label = "np.gradient", c="b")
        plt.plot(self.x,analyticdtdx_plot, label = "analytic derivative",c=(0.6,0,0.4))
        plt.xlabel("Position (m)")
        plt.ylabel("dt/dx (K/m)")
        plt.title("dt/dx (K/m) vs Position (m)")
        plt.legend()
        plt.savefig("dtdx.png")
        plt.close()

        # ii
        edgeSlice = np.abs(self.npdtdx[0,:] - self.analyticdtdx[0,:])
        insideSlice = np.abs(self.npdtdx[1,:] - self.analyticdtdx[1,:])
        plt.plot(self.x, edgeSlice, c = 'g')
        plt.plot(self.x, insideSlice, c = 'r')
        # You can view this plot to see how i determined the difference in error if you want to
        # plt.show()
        plt.close()

    def parte(self):
        vectorfield = [self.analyticdtdx, self.analyticdtdy]
        plot = plt.contourf(self.x,self.y,self.z)
        plt.quiver(self.gridx, self.gridy, vectorfield[0], vectorfield[1], scale = 3500)
        bar = plt.colorbar(plot)
        bar.set_label("Temperature (K)")
        plt.xlabel("Position (m)")
        plt.ylabel("Position (m)")
        plt.savefig("t_plateWithArrows.png")
        plt.close()




if __name__ == "__main__":
    assignment = assignment6()
    assignment.parta()
    assignment.partb()
    assignment.partc()
    assignment.partd()
    assignment.parte()