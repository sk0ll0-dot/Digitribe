.syntax unified
.thumb
.section .entry,"ax"
.thumb_func
app_next:
 bl standard_init
 pop {r1,r2,r4,r5,r6,pc}
.global sd_cmd
.type sd_cmd,%function
.thumb_set sd_cmd,0x80004739
