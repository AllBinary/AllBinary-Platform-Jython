# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.math.permutations

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class IntPermutationVisitor(Visitor):
    def _java_defaults(self):
        vars(self).setdefault("data", None)
        vars(self).setdefault("stringBuilder", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if "data" not in vars(self): self.data = None
        self.stringBuilder = StringMaker()
    

    @java_hints(data="list[int]")
    def __init__(self, data):
        IntPermutationVisitor._java_defaults(self)
        super(IntPermutationVisitor, self).__init__()
        IntPermutationVisitor._init_fields(self)
        self.data = data
    

    @java_hints(anyType="object")
    def visit(self, anyType):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.stringBuilder.delete(0, self.stringBuilder.length())
        self.print_(self.data, self.stringBuilder)
        return NullUtil.getInstance().NULL_OBJECT
    

    @java_hints(data="list[int]")
    def print__j1(self, data):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuilder = StringMaker()
        self.print_(data, stringBuilder)
    

    @java_hints(data="list[int]", stringBuilder="StringMaker")
    def print__j2(self, data, stringBuilder):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        size = len(data)
        for i in range(0, size):
            stringBuilder.appendint(data[i])
            stringBuilder.append(commonSeps.SPACE)
        print((_js if [_js for _js in (unicode(stringBuilder),)][0] is not None else "null"))

    def print_(self, *args):
        implementation = IntPermutationVisitor.__dict__.get("print__j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, IntPermutationVisitor)(*args)
        return super(IntPermutationVisitor, self).print_(*args)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


