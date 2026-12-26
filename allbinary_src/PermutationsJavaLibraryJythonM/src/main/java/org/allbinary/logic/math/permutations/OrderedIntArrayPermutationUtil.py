# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2011 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.logic.math.permutations

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OrderedIntArrayPermutationUtil(object):
    instance = None

    def _init_fields(self):
        self.TOTAL_ITERATIONS_TABLE = "Total Iterations: "
        self.FINISHED = "\nFINISHED"
    

    @staticmethod
    def getInstance():
        return OrderedIntArrayPermutationUtil.instance
    

    def __init__(self):
        OrderedIntArrayPermutationUtil._init_fields(self)
    

    @java_hints(data="list[int]")
    def getNext(self, data):
        length = len(data)
        i = (_jw if [_jw for _jw in (length - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        while data[i - 1] >= data[i]:
            i = (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        j = length
        while data[j - 1] <= data[i - 1]:
            j = (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.swap(data, (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        i = i + 1 if i != 2147483647 else -2147483648
        j = length
        while i < j:
            self.swap(data, (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            i = i + 1 if i != 2147483647 else -2147483648
            j = j - 1 if j != -2147483648 else 2147483647
    

    @java_hints(data="list[int]", a="int", b="int")
    def swap(self, data, a, b):
        temp = data[a]
        data[a] = data[b]
        data[b] = temp
    

    @java_hints(dataLength="int")
    def factorial(self, dataLength):
        temp = 1
        if dataLength > 1:
            for i in range(1, dataLength + 1):
                temp = (_jw if [_jw for _jw in (temp * i,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        return temp
    

    @java_hints(data="list[int]", visitor="Visitor")
    def generate(self, data, visitor):
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        iterations = self.factorial(len(data))
        print((self.TOTAL_ITERATIONS_TABLE if self.TOTAL_ITERATIONS_TABLE is not None else "null"), end="")
        print(unicode(iterations))
        for count in range(0, (_jw if [_jw for _jw in (iterations - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)):
            self.getNext(data)
            visitor.visit(self)
        print((self.FINISHED if self.FINISHED is not None else "null"))
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.logic.math.permutations.IntPermutationVisitor import IntPermutationVisitor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        TOTAL = 3
        data = [0] * (TOTAL)
        for i in range(0, TOTAL):
            data[i] = i
        permutationVisitor = IntPermutationVisitor(data)
        ORIGINAL_DATA_LABEL = "Original Data: "
        print((ORIGINAL_DATA_LABEL if ORIGINAL_DATA_LABEL is not None else "null"), end="")
        permutationVisitor.print_(data, StringMaker())
        OrderedIntArrayPermutationUtil.getInstance().generate(data, permutationVisitor)
# from org.allbinary.logic.util.visitor.Visitor import Visitor
# from org.allbinary.logic.string.StringMaker import StringMaker


def _OrderedIntArrayPermutationUtil_instance():
    return OrderedIntArrayPermutationUtil()

lazy_static(OrderedIntArrayPermutationUtil, "instance", _OrderedIntArrayPermutationUtil_instance)

