import numpy as np




def main():

    '''
    x_1 = np.array([1, 2, 3])

    print(x_1)

    x_2 = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )

    x_3 = np.array(
        [[[1, 2], [3, 4], [5, 6]],
         [[7, 8], [9, 10], [11, 12]]]
    )

    for x in [x_1, x_2, x_3]:
        print("---------")
        print(x.ndim, x.shape)
        print(x)

    x_z = np.zeros(2,3)
    x_z = np.ones(2,3)
    x_z = np.random.rand(2,3)
    print(x_z)
    
------------------------------
    x = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )
    result = x * 3
    print(x)
    print(result)

------------------------------
    x = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )
    y = np.array(
        [[10, 20, 30],
         [40, 50, 60]]
    )

    result = x + y
    print(x)
    print(result)

------------------------------
    x = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )
    y = np.array(
        [[10, 20],
         [30, 40],
         [50, 60]]
    )

    result = np.dot(x, y)
    print(result)

------------------------------
    x = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )
    y = np.array(
        [[10, 20, 30],
         [40, 50, 60]]
    )

    resuly = x.reshape(3,2)
    resuly = x.flatten()
    resuly = x[:,1]
    resuly = np.concatenate([x,y],0)

    print(resuly)

------------------------------
    '''
    x = np.array(
        [[1, 2, 3],
         [4, 5, 6]]
    )
    y = np.array(
        [[10, 20, 30],
         [40, 50, 60]]
    )

    resuly = np.concatenate([x,y],0)
    print(resuly)




if __name__ == "__main__":
    main()
