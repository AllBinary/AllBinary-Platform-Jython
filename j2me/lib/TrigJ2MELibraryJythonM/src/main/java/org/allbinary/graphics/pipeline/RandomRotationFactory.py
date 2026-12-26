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
# package org.allbinary.graphics.pipeline

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RandomRotationFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.myRandomFactory = MyRandomFactory.getInstance()
        self.angleFactory = AngleFactory.getInstance()

    def __init__(self):
        RandomRotationFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RandomRotationFactory.instance
    

    # throws Exception
    @java_hints(vector="BasicArrayList", howMuch="int")
    def getInstanceList(self, vector, howMuch):
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        graphicsPipe = BasicGraphicsPipeline(vector)
        graphicsPipe.createMatrix()
        graphicsPipe.rotateToAngle(self.angleFactory.getAt(self.getNextRandomAngle(howMuch)))
        return graphicsPipe.getMatrix()
    

    @java_hints(howMuch="int")
    def getNextRandomAngle(self, howMuch):
        return self.myRandomFactory.getNextInt((_jw if [_jw for _jw in (howMuch * 10,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _RandomRotationFactory_instance():
    return RandomRotationFactory()

lazy_static(RandomRotationFactory, "instance", _RandomRotationFactory_instance)

