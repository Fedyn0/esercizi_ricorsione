def dichotomic(input_list, val):

    if len(input_list) == 1:
        if val == input_list[0]:
            return True
        else:
            return False
    else:
        index = len(input_list) // 2
        return (dichotomic(input_list[:index], val)
            or dichotomic(input_list[index:], val))


if __name__ == '__main__':
    sequenza = [n for n in range(1,10000000)]
    print(dichotomic(sequenza, 4))
    print(dichotomic(sequenza, 11))