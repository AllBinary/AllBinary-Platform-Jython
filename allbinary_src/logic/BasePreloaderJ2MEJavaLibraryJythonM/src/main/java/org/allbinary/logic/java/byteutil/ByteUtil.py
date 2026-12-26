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
# package org.allbinary.logic.java.byteutil

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ByteUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ByteUtil.instance
    

    def __init__(self):
        pass
    

    @java_hints(array="list[int]", mask="int")
    def xor(self, array, mask):
        bytes = [0] * (len(array))
        size = len(array)
        index = 0
        currentByte = 0
        while index < size:
            currentByte = array[index]
            bytes[index] = ((int((currentByte ^ mask)) + 128) % 256 - 128)
            index = index + 1 if index != 2147483647 else -2147483648
        return bytes
    

    @java_hints(array="list[int]")
    def not_(self, array):
        bytes = [0] * (len(array))
        size = len(array)
        index = 0
        while index < size:
            bytes[index] = ((int(~(array[index])) + 128) % 256 - 128)
            index = index + 1 if index != 2147483647 else -2147483648
        return bytes
    

    @java_hints(array="list[int]", index="int")
    def xorByte(self, array, index):
        mask = 0
        if index == 0:
            mask = 1
        if index == 1:
            mask = 2
        if index == 2:
            mask = 4
        if index == 3:
            mask = 8
        if index == 4:
            mask = 16
        if index == 5:
            mask = 32
        if index == 6:
            mask = 64
        if index == 7:
            mask = ((int(-127) + 128) % 256 - 128)
        return self.xor(array, mask)
    

    @java_hints(newByteArray="list[int]", oldByteArray="list[int]")
    def compare(self, newByteArray, oldByteArray):
        if len(newByteArray) != len(oldByteArray):
            return False
        else:
            pass
        size = len(newByteArray)
        for index in range(0, size):
            if newByteArray[index] != oldByteArray[index]:
                return False
        return True
    

    @java_hints(newByteArray="list[int]", newSize="int", oldByteArray="list[int]", stats="list[int]")
    def compareWithStats(self, newByteArray, newSize, oldByteArray, stats):
        if newSize != len(oldByteArray):
            stats[0] = -1
            stats[2] = newSize
            stats[3] = len(oldByteArray)
            return False
        else:
            stats[0] = newSize
        stats[1] = 0
        size = newSize
        for index in range(0, size):
            if newByteArray[index] != oldByteArray[index]:
                return False
            stats[1] = stats[1] + 1 if stats[1] != 2147483647 else -2147483648
        return True


def _ByteUtil_instance():
    return ByteUtil()

lazy_static(ByteUtil, "instance", _ByteUtil_instance)

