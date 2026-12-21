@ SPDX-License-Identifier: AGPL-3.0-or-later
@ Standalone bench probe, expects initialized ARM supervisor mode and USB PHY.
.syntax unified
.arm
.section .entry,"ax"
.global _start
_start:
 mrs r0,cpsr
 orr r0,r0,#0xc0
 msr cpsr_c,r0
 ldr sp,=0x80008000
 ldr r0,=__begin
 ldr r1,=__end
 mov r2,#0
1: cmp r0,r1
 strlo r2,[r0],#4
 blo 1b
 bl heartbeat
2: b 2b

// ARM-only instructions used by the Thumb loader.
.text
.arm
.global current_mode, control_reg, drain_writes, enter_tail
.type current_mode,%function
.type control_reg,%function
.type drain_writes,%function
.type enter_tail,%function
current_mode:
 mrs r0,cpsr
 bx lr
control_reg:
 mrc p15,0,r0,c1,c0,0
 bx lr
drain_writes:
 mov r0,#0
 mcr p15,0,r0,c7,c10,4
 bx lr
enter_tail:
 mov sp,r0
 bx r1
