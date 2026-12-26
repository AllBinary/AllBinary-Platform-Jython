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


class OrderedObjectArrayPermutationUtil(object):
    instance = None

    def _init_fields(self):
        self.TOTAL_ITERATIONS_TABLE = "Total Iterations: "
        self.FINISHED = "\nFINISHED"
    

    @staticmethod
    def getInstance():
        return OrderedObjectArrayPermutationUtil.instance
    

    def __init__(self):
        OrderedObjectArrayPermutationUtil._init_fields(self)
    

    @java_hints(data="list[object]")
    def getNext(self, data):
        from ab.org.allbinary.TsUtil import TsUtil
        length = len(data)
        i = (_jw if [_jw for _jw in (length - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        tsUtil = TsUtil.getInstance()
        while tsUtil.hashCode(data[i - 1]) >= tsUtil.hashCode(data[i]):
            i = (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        j = length
        while tsUtil.hashCode(data[j - 1]) <= tsUtil.hashCode(data[i - 1]):
            j = (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.swap(data, (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        i = i + 1 if i != 2147483647 else -2147483648
        j = length
        while i < j:
            self.swap(data, (_jw if [_jw for _jw in (i - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (j - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            i = i + 1 if i != 2147483647 else -2147483648
            j = j - 1 if j != -2147483648 else 2147483647
    

    @java_hints(data="list[object]", a="int", b="int")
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
    

    @java_hints(data="list[object]", visitor="Visitor")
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
        from ab.org.allbinary.logic.math.permutations.ComparableObject import ComparableObject
        from ab.org.allbinary.logic.math.permutations.ObjectPermutationVisitor import ObjectPermutationVisitor
        TOTAL = 7
        data = [None] * (TOTAL)
        for i in range(0, TOTAL):
            data[i] = ComparableObject()
        Arrays.sort(data)
        permutationVisitor = ObjectPermutationVisitor(data)
        ORIGINAL_DATA_LABEL = "Original Data: "
        print((ORIGINAL_DATA_LABEL if ORIGINAL_DATA_LABEL is not None else "null"), end="")
        permutationVisitor.visit(data)
        OrderedObjectArrayPermutationUtil.getInstance().generate(data, permutationVisitor)
# from java.util.Arrays import Arrays
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.util.visitor.Visitor import Visitor


def _OrderedObjectArrayPermutationUtil_instance():
    return OrderedObjectArrayPermutationUtil()

lazy_static(OrderedObjectArrayPermutationUtil, "instance", _OrderedObjectArrayPermutationUtil_instance)

