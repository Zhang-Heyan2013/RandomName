import random
import math
from mode.wrong import *
from mode.personinfo import PersonInfo
from mode.other import is_integer

#定义字段完整性检查函数
def _check_info_fields(all_info:list[PersonInfo], *fields:str)-> bool:
    if not all_info:
        return False
    warning_dict:dict = {
        "name": no_name,
        "sex": no_sex,
        "number": no_number,
        "weight": no_weight
    }
    no_data:bool = False
    for field in fields:
        if getattr(all_info[0], field) is None:
            print_warning(warning_dict[field])
            no_data = True
    return not no_data

#定义权重校验函数
def _check_weight_values(weight_list:list)-> bool:
    if any(weight < 0 for weight in weight_list) or sum(weight_list) <= 0:
        print_warning('权重必须为非负数且总和大于零')
        return False
    return True

#定义按权重抽取一个索引函数
def _weighted_index(weight_list:list)-> int:
    if sum(weight_list) <= 0:
        return random.randrange(len(weight_list))
    return random.choices(range(len(weight_list)), weights=weight_list, k=1)[0]

#定义按权重无放回抽取多个索引函数
def _weighted_indices(weight_list:list, num:int)-> list:
    remaining:list = list(range(len(weight_list)))
    selected_index:list = []
    while len(selected_index) < num:
        remaining_weight:list = []
        for i in remaining:
            remaining_weight.append(weight_list[i])
        if sum(remaining_weight) <= 0:
            position = random.randrange(len(remaining))
        else:
            position = random.choices(range(len(remaining)), weights=remaining_weight, k=1)[0]
        selected_index.append(remaining.pop(position))
    return selected_index

#定义动态权重缩放函数
def _scale_dynamic_weights(weight_list:list)-> None:
    if any(weight <= 100 for weight in weight_list):
        for i in range(len(weight_list)):
            weight_list[i] = 1000 * weight_list[i]

#定义动态权重分组准备函数
def _prepare_dynamic_weights(weight_list:list[int], index_list:list[int])-> list[int]:
    group_weight:list = []
    for i in index_list:
        group_weight.append(weight_list[i])
    _scale_dynamic_weights(group_weight)
    for i in range(len(index_list)):
        weight_list[index_list[i]] = group_weight[i]
    return group_weight

#定义1.单人姓名抽取函数
def single_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data = False
    if all_info[0].name is None:
        print_warning(no_name)
        no_data = True
    if no_data:
        return
    
    name_list:list = []
    for info in all_info:
        name_list.append(info.name)
    #功能逻辑
    while True:
        mode_input = input('请按回车键抽取姓名\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        print()
        print(random.choice(name_list))
        print()

#定义2.多人姓名抽取函数
def multiple_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data = False
    if all_info[0].name is None:
        print_warning(no_name)
        no_data = True
    if no_data:
        return

    name_list:list = []
    for info in all_info:
        name_list.append(info.name)

    #功能逻辑
    while True:
        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(name_list):
            random.shuffle(name_list)
            print(*name_list[:num])
        else:
            print_warning(f"姓名数量不足,仅{len(name_list)}个,无法抽取")
            print('\n')

#定义3.单人编号抽取函数
def single_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data = False
    if all_info[0].number is None:
        print_warning(no_number)
        no_data = True
    if no_data:
        return

    num_list:list = []
    for info in all_info:
        num_list.append(info.number)

    #功能逻辑
    while True:
        mode_input = input('请按回车键抽取编号\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        print()
        print(random.choice(num_list))
        print()

#定义4.多编号抽取函数
def multiple_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data = False
    if all_info[0].number is None:
        print_warning(no_number)
        no_data = True
    if no_data:
        return
    
    num_list:list = []
    for info in all_info:
        num_list.append(info.number)
    
    #功能逻辑
    while True:
        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(num_list):
            random.shuffle(num_list)
            for i in num_list[:num]:
                print(i,end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(num_list)}个,无法抽取")
            print('\n')

#定义5.单人性别选择姓名抽取函数
def single_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data = False
    if all_info[0].name is None:
        print_warning(no_name)
        no_data = True
    if all_info[0].sex is None:
        print_warning(no_sex)
        no_data = True
    if no_data:
        return

    male_name_list:list = []
    female_name_list:list = []
    for info in all_info:
        if info.sex:
            male_name_list.append(info.name)
        else:
            female_name_list.append(info.name)
        
    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_name_list != []:
                print(random.choice(male_name_list))
                print()
            else:
                print_warning("无男性数据")
        elif sex_choice == "b":
            if female_name_list != []:
                print(random.choice(female_name_list))
                print()
            else:
                print_warning("无女性数据")
        else:
            print(random.choice(male_name_list + female_name_list))
            print()

#定义6.多人性别选择姓名抽取函数
def multiple_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "sex"):
        return

    male_name_list:list = []
    female_name_list:list = []
    for info in all_info:
        if info.sex:
            male_name_list.append(info.name)
        else:
            female_name_list.append(info.name)

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            name_list = male_name_list
            if name_list == []:
                print_warning("无男性数据")
                continue
        elif sex_choice == "b":
            name_list = female_name_list
            if name_list == []:
                print_warning("无女性数据")
                continue
        else:
            name_list = male_name_list + female_name_list

        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(name_list):
            random.shuffle(name_list)
            print(*name_list[:num])
        else:
            print_warning(f"姓名数量不足,仅{len(name_list)}个,无法抽取")
            print('\n')

#定义7.单人性别选择编号抽取函数
def single_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex"):
        return

    male_number_list:list = []
    female_number_list:list = []
    for info in all_info:
        if info.sex:
            male_number_list.append(info.number)
        else:
            female_number_list.append(info.number)

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_number_list != []:
                print(random.choice(male_number_list))
                print()
            else:
                print_warning("无男性数据")
        elif sex_choice == "b":
            if female_number_list != []:
                print(random.choice(female_number_list))
                print()
            else:
                print_warning("无女性数据")
        else:
            print(random.choice(male_number_list + female_number_list))
            print()

#定义8.多人性别选择编号抽取函数
def multiple_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex"):
        return

    male_number_list:list = []
    female_number_list:list = []
    for info in all_info:
        if info.sex:
            male_number_list.append(info.number)
        else:
            female_number_list.append(info.number)

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            number_list = male_number_list
            if number_list == []:
                print_warning("无男性数据")
                continue
        elif sex_choice == "b":
            number_list = female_number_list
            if number_list == []:
                print_warning("无女性数据")
                continue
        else:
            number_list = male_number_list + female_number_list

        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(number_list):
            random.shuffle(number_list)
            for i in number_list[:num]:
                print(i,end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(number_list)}个,无法抽取")
            print('\n')

#定义9.单人权重姓名抽取函数
def single_weighted_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    for info in all_info:
        name_list.append(info.name)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请按回车键抽取姓名\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        else:
            rand_val = _weighted_index(weight_list)
            print()
            print(name_list[rand_val])
            print()
    
#定义10.多人权重姓名抽取函数
def multiple_weighted_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    for info in all_info:
        name_list.append(info.name)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(name_list):
            selected_index = _weighted_indices(weight_list, num)
            print(*[name_list[i] for i in selected_index])
        else:
            print_warning(f"姓名数量不足,仅{len(name_list)}个,无法抽取")
            print('\n')

#定义11.单人权重编号抽取函数
def single_weighted_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    for info in all_info:
        num_list.append(info.number)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请按回车键抽取编号\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        else:
            rand_val = _weighted_index(weight_list)
            print()
            print(num_list[rand_val])
            print()

#定义12.多人权重编号抽取函数
def multiple_weighted_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    for info in all_info:
        num_list.append(info.number)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(num_list):
            selected_index = _weighted_indices(weight_list, num)
            for i in selected_index:
                print(num_list[i],end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(num_list)}个,无法抽取")
            print('\n')

#定义13.单人权重性别选择姓名抽取函数
def single_weighted_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "sex", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        name_list.append(all_info[i].name)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        group_weight = [weight_list[i] for i in index_list]
        if sum(group_weight) <= 0:
            print_warning('权重必须为非负数且总和大于零')
            continue
        rand_val = _weighted_index(group_weight)
        print(name_list[index_list[rand_val]])
        print()

#定义14.多人权重性别选择姓名抽取函数
def multiple_weighted_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "sex", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        name_list.append(all_info[i].name)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(index_list):
            group_weight = [weight_list[i] for i in index_list]
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            print(*[name_list[index_list[i]] for i in selected_index])
        else:
            print_warning(f"姓名数量不足,仅{len(index_list)}个,无法抽取")
            print('\n')

#定义15.单人权重性别选择编号抽取函数
def single_weighted_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        num_list.append(all_info[i].number)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        group_weight = [weight_list[i] for i in index_list]
        if sum(group_weight) <= 0:
            print_warning('权重必须为非负数且总和大于零')
            continue
        rand_val = _weighted_index(group_weight)
        print(num_list[index_list[rand_val]])
        print()

#定义16.多人权重性别选择编号抽取函数
def multiple_weighted_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        num_list.append(all_info[i].number)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(index_list):
            group_weight = [weight_list[i] for i in index_list]
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            for i in selected_index:
                print(num_list[index_list[i]],end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(index_list)}个,无法抽取")
            print('\n')

#定义17.单人动态权重姓名抽取函数
def single_dynamic_weighted_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    no_data:bool = False 
    if all_info[0].name is None:
        print_warning(no_name)
        no_data = True
    if all_info[0].weight is None:
        print_warning(no_weight)
        no_data = True
    if no_data:
        return
    
    name_list:list = []
    weight_list:list = []
    for info in all_info:
        name_list.append(info.name)
        weight_list.append(info.weight)

    if any(weight < 0 for weight in weight_list) or sum(weight_list) <= 0:
        print_warning('权重必须为非负数且总和大于零')
        return
    
        #功能逻辑
    while True:
        _:bool = False
        for i in weight_list:
            if i <= 100:
                _:bool = True
        if _:
            for i in range(len(all_info)):
                weight_list[i] = 1000 * weight_list[i]

        mode_input = input('请按回车键抽取姓名\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        else:
            rand_val = random.choices(range(len(all_info)), weights=weight_list, k=1)[0]
            print()
            print(name_list[rand_val])
            weight_list[rand_val] = int(math.sqrt(weight_list[rand_val]))
            print()

#定义18.多人动态权重姓名抽取函数
def multiple_dynamic_weighted_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    for info in all_info:
        name_list.append(info.name)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(name_list):
            index_list = list(range(len(all_info)))
            group_weight = _prepare_dynamic_weights(weight_list, index_list)
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            for i in selected_index:
                weight_list[i] = int(math.sqrt(weight_list[i]))
            print(*[name_list[i] for i in selected_index])
        else:
            print_warning(f"姓名数量不足,仅{len(name_list)}个,无法抽取")
            print('\n')

#定义19.单人动态权重编号抽取函数
def single_dynamic_weighted_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    for info in all_info:
        num_list.append(info.number)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        index_list = list(range(len(all_info)))
        group_weight = _prepare_dynamic_weights(weight_list, index_list)
        if sum(group_weight) <= 0:
            print_warning('权重必须为非负数且总和大于零')
            return

        mode_input = input('请按回车键抽取编号\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break
        else:
            rand_val = _weighted_index(group_weight)
            print()
            print(num_list[rand_val])
            weight_list[rand_val] = int(math.sqrt(weight_list[rand_val]))
            print()

#定义20.多人动态权重编号抽取函数
def multiple_dynamic_weighted_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    for info in all_info:
        num_list.append(info.number)
        weight_list.append(info.weight)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(num_list):
            index_list = list(range(len(all_info)))
            group_weight = _prepare_dynamic_weights(weight_list, index_list)
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            for i in selected_index:
                weight_list[i] = int(math.sqrt(weight_list[i]))
            for i in selected_index:
                print(num_list[i],end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(num_list)}个,无法抽取")
            print('\n')

#定义21.单人动态权重性别选择姓名抽取函数
def single_dynamic_weighted_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "sex", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        name_list.append(all_info[i].name)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        group_weight = _prepare_dynamic_weights(weight_list, index_list)
        if sum(group_weight) <= 0:
            print_warning('权重必须为非负数且总和大于零')
            continue
        rand_val = _weighted_index(group_weight)
        chosen_index = index_list[rand_val]
        print(name_list[chosen_index])
        weight_list[chosen_index] = int(math.sqrt(weight_list[chosen_index]))
        print()

#定义22.多人动态权重性别选择姓名抽取函数
def multiple_dynamic_weighted_gender_select_name_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "name", "sex", "weight"):
        return

    name_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        name_list.append(all_info[i].name)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        mode_input = input('请输入抽取姓名个数\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(index_list):
            group_weight = _prepare_dynamic_weights(weight_list, index_list)
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            chosen_index_list = [index_list[i] for i in selected_index]
            for i in chosen_index_list:
                weight_list[i] = int(math.sqrt(weight_list[i]))
            print(*[name_list[i] for i in chosen_index_list])
        else:
            print_warning(f"姓名数量不足,仅{len(index_list)}个,无法抽取")
            print('\n')

#定义23.单人动态权重性别选择编号抽取函数
def single_dynamic_weighted_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        num_list.append(all_info[i].number)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        print()
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        group_weight = _prepare_dynamic_weights(weight_list, index_list)
        if sum(group_weight) <= 0:
            print_warning('权重必须为非负数且总和大于零')
            continue
        rand_val = _weighted_index(group_weight)
        chosen_index = index_list[rand_val]
        print(num_list[chosen_index])
        weight_list[chosen_index] = int(math.sqrt(weight_list[chosen_index]))
        print()

#定义24.多人动态权重性别选择编号抽取函数
def multiple_dynamic_weighted_gender_select_number_pick(all_info:list[PersonInfo])-> None:
    #信息提取
    if not _check_info_fields(all_info, "number", "sex", "weight"):
        return

    num_list:list = []
    weight_list:list = []
    male_index_list:list = []
    female_index_list:list = []
    for i in range(len(all_info)):
        num_list.append(all_info[i].number)
        weight_list.append(all_info[i].weight)
        if all_info[i].sex:
            male_index_list.append(i)
        else:
            female_index_list.append(i)

    if not _check_weight_values(weight_list):
        return

    #功能逻辑
    while True:
        sex_choice = input('输入"a"抽取男性,"b"抽取女性\n输入其他内容抽取全部，输入"exit"退出运行,"quit"重新选择模式:')
        if sex_choice == "exit":
            sys.exit(normal_exit)
        elif sex_choice == "quit":
            break
        elif sex_choice == "a":
            if male_index_list == []:
                print_warning("无男性数据")
                continue
            index_list = male_index_list
        elif sex_choice == "b":
            if female_index_list == []:
                print_warning("无女性数据")
                continue
            index_list = female_index_list
        else:
            index_list = list(range(len(all_info)))

        mode_input = input('请输入抽取编号数量\n或输入"exit"退出运行,"quit"重新选择模式')
        if mode_input == "exit":
            sys.exit(normal_exit)
        elif mode_input == "quit":
            break

        num = 0
        if mode_input == "":
            num = 1
        else:
            try:
                num = int(mode_input)
            except ValueError:
                print_warning('请输入整数')
                continue
        print()
        if num <= 0:
            print_warning("请输入正整数")
        elif num <= len(index_list):
            group_weight = _prepare_dynamic_weights(weight_list, index_list)
            if sum(group_weight) <= 0:
                print_warning('权重必须为非负数且总和大于零')
                continue
            selected_index = _weighted_indices(group_weight, num)
            chosen_index_list = [index_list[i] for i in selected_index]
            for i in chosen_index_list:
                weight_list[i] = int(math.sqrt(weight_list[i]))
            for i in chosen_index_list:
                print(num_list[i],end=" ")
            print("\n")
        else:
            print_warning(f"编号数量不足,仅{len(index_list)}个,无法抽取")
            print('\n')
