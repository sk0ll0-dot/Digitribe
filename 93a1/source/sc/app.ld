SECTIONS {
 .early 0x800049fe : { *(.entry) *(.identify) }
 ASSERT(. <= 0x80004ad8,"early area")
 .late 0x8001fcd8 : { *(.initialize) *(.transfer) *(.text*) *(.rodata*) *(.data*) *(.bss*) . = ALIGN(4); }
 ASSERT(. <= 0x8001fe00,"app size")
}
