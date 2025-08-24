from hidden_lib import try_write_worm

def write_worm():
    # Write your code here.
    pass

    for 佛祖 in range(0,38):
        try:
            try_write_worm("boot_{}.txt".format(佛祖))
            return "boot_{}.txt".format(佛祖)
        except IOError:
            pass
        
# write_worm()