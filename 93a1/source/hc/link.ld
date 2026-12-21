ENTRY(_start)
SECTIONS {
 .entry 0x80000000 : { *(.entry) }
 .text : { *(.text*) *(.rodata*) *(.data*) }
 .finish : { . = ALIGN(32); first = .; KEEP(*(.entryfinish)) KEEP(*(.finishcode)) . = ALIGN(32); last = .; }
 ASSERT(last-first<=1024,"tail too large")
 ASSERT(. <= 0x80001ff8,"overflow: last 8 bytes hold the DGTBOOT trailer")
 . = 0x80004000;
 .bss (NOLOAD) : { . = ALIGN(4); __begin = .; *(.bss*) . = ALIGN(4); __end = .; }
 ASSERT(. <= 0x80005000,"USB probe too large")
}
