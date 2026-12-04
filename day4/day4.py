
# # Original solution
# def get_instr_length(code: str):

#     if len(set(code)) <= 1:
#         return 1
    
#     idx_dict = {color: [] for color in "roygbv"}
#     for i, color in enumerate(code):
#         if color not in idx_dict:
#             continue
#         idx_dict[color].append(i)

#     num_nonempty = 0
#     for color, idxs in idx_dict.items():
#         if idxs:
#             num_nonempty += 1

#     for mod in range(num_nonempty, len(code)):
#         valid = True
#         mod_dict = {}
#         for color, idxs in idx_dict.items():
#             if not valid:
#                 break
#             for idx in idxs:
#                 k = idx % mod
#                 if k in mod_dict and color != mod_dict[k]:
#                     valid = False
#                     break
#                 else:
#                     mod_dict[k] = color
#         if valid:
#             return mod

#     return len(code)


def get_instr_length(code: str):
    if len(set(code)) <= 1:
            return 1
    
    for mod in range(1, len(code)):
        valid = True
        mod_dict = {}
        
        for i, color in enumerate(code):
            if not valid:
                break
            if color == "?":
                continue

            k = i % mod
            if k in mod_dict and color != mod_dict[k]:
                valid = False
                break
            else:
                mod_dict[k] = color

        if valid:
            return mod
        
    return len(code)


# Part 1.
with open("input.txt", 'r') as f:
    total = 0
    for line in f:
        instr_len = get_instr_length(line.strip())
        total += instr_len
    print("Part 1:", total) # 7862

# Part 2.
with open("input.txt", 'r') as f:
    full_code = ''.join(f.read().splitlines())
    print("Part 2:", get_instr_length(full_code)) # 1749
