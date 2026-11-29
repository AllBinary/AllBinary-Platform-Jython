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

from ab.java.lang.System import System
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
    

    def getNext(self, data):
        length = len(data)
        i = length - 1
        while data[i - 1] >= data[i]:
            i = i - 1
        j = length
        while data[j - 1] <= data[i - 1]:
            j = j - 1
        self.swap(data, i - 1, j - 1)
        i += 1
        j = length
        while i < j:
            self.swap(data, i - 1, j - 1)
            i += 1
            j -= 1
    

    def swap(self, data, a, b):
        temp = data[a]
        data[a] = data[b]
        data[b] = temp
    

    def factorial(self, dataLength):
        temp = 1
        if dataLength > 1:
            for i in range(1, dataLength + 1):
                temp *= i
        return temp
    

    def generate(self, data, visitor):
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        iterations = self.factorial(len(data))
        print(self.TOTAL_ITERATIONS_TABLE, end="")
        print(iterations)
        for count in range(0, iterations - 1):
            self.getNext(data)
            visitor.visit(self)
        print(self.FINISHED)
    

    @staticmethod
    def main(args):
        from ab.org.allbinary.logic.math.permutations.IntPermutationVisitor import IntPermutationVisitor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        TOTAL = 3
        data = [0] * (TOTAL)
        for i in range(0, TOTAL):
            data[i] = i
        permutationVisitor = IntPermutationVisitor(data)
        ORIGINAL_DATA_LABEL = "Original Data: "
        print(ORIGINAL_DATA_LABEL, end="")
        permutationVisitor.print_(data, StringMaker())
        OrderedIntArrayPermutationUtil.getInstance().generate(data, permutationVisitor)
# from org.allbinary.logic.util.visitor.Visitor import Visitor
# from org.allbinary.logic.string.StringMaker import StringMaker


def _OrderedIntArrayPermutationUtil_instance():
    return OrderedIntArrayPermutationUtil()

lazy_static(OrderedIntArrayPermutationUtil, "instance", _OrderedIntArrayPermutationUtil_instance)

