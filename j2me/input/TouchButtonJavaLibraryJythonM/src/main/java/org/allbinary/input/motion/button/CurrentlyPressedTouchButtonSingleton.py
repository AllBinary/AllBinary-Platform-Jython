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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CurrentlyPressedTouchButtonSingleton(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return CurrentlyPressedTouchButtonSingleton.instance
    

    def __init__(self):
        CurrentlyPressedTouchButtonSingleton._init_fields(self)
    

    def size(self):
        return self.list_.size()
    

    @java_hints(index="int")
    def removeAt(self, index):
        return self.list_.removeAt(index)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def remove(self, touchButtonInput):
        return self.list_.remove(touchButtonInput)
    

    @java_hints(index="int")
    def get(self, index):
        return self.list_.objectArray[index]
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def contains(self, touchButtonInput):
        return self.list_.contains(touchButtonInput)
    

    @java_hints(touchButtonInput="TouchButtonInput")
    def add(self, touchButtonInput):
        self.list_.add(touchButtonInput)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _CurrentlyPressedTouchButtonSingleton_instance():
    return CurrentlyPressedTouchButtonSingleton()

lazy_static(CurrentlyPressedTouchButtonSingleton, "instance", _CurrentlyPressedTouchButtonSingleton_instance)

