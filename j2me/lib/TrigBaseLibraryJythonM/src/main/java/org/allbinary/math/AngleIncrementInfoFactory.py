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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AngleIncrementInfoFactory(object):
    instance = None

    def _init_fields(self):
        self.angleIncrementInfo = [None] * (AngleFactory.getInstance().TOTAL_ANGLE)

    def __init__(self):
        AngleIncrementInfoFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AngleIncrementInfoFactory.instance
    

    @java_hints(angleIncrement="int")
    def getAt(self, angleIncrement):
        from ab.org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
        halfAngleIncrement = (int(angleIncrement) >> (int(1) & 31))
        angleIncrementInfo = None
        angleIncrementInfoCanBeNull = self.angleIncrementInfo[halfAngleIncrement]
        if angleIncrementInfoCanBeNull is None:
            angleIncrementInfo = AngleIncrementInfo(angleIncrement)
            self.angleIncrementInfo[halfAngleIncrement] = angleIncrementInfo
            return angleIncrementInfo
        else:
            angleIncrementInfo = angleIncrementInfoCanBeNull
        return angleIncrementInfo
from ab.org.allbinary.math.AngleFactory import AngleFactory


def _AngleIncrementInfoFactory_instance():
    return AngleIncrementInfoFactory()

lazy_static(AngleIncrementInfoFactory, "instance", _AngleIncrementInfoFactory_instance)

