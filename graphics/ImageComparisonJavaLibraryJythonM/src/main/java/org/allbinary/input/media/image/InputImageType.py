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
# package org.allbinary.input.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputImageType(object):
    hashMap = None
    TYPE_VECTOR = None
    CAPTURE = None
    COMPARISON = None
    MOTION = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "index" not in vars(self): self.index = 0
    

    @java_hints(name="str", index="int")
    def __init__(self, name, index):
        InputImageType._init_fields(self)
        self.name = name
        self.index = index
        InputImageType.TYPE_VECTOR.add(self)
        InputImageType.hashMap.put(self.getName(), self)
    

    def toString(self):
        return "ImageType: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null")

    def __str__(self):
        return self.toString()
    

    def getName(self):
        return self.name
    

    @staticmethod
    @java_hints(imageTypeString="str")
    def getInstance(imageTypeString):
        return InputImageType.hashMap.get(imageTypeString)
    

    @staticmethod
    def getAllAsVector():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return InputImageType.TYPE_VECTOR
    

    def getIndex(self):
        return self.index
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


def _InputImageType_hashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(InputImageType, "hashMap", _InputImageType_hashMap)

def _InputImageType_TYPE_VECTOR():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(InputImageType, "TYPE_VECTOR", _InputImageType_TYPE_VECTOR)

def _InputImageType_CAPTURE():
    return InputImageType("Capture", 0)

lazy_static(InputImageType, "CAPTURE", _InputImageType_CAPTURE)

def _InputImageType_COMPARISON():
    return InputImageType("Comparison", 1)

lazy_static(InputImageType, "COMPARISON", _InputImageType_COMPARISON)

def _InputImageType_MOTION():
    return InputImageType("Motion", 2)

lazy_static(InputImageType, "MOTION", _InputImageType_MOTION)

