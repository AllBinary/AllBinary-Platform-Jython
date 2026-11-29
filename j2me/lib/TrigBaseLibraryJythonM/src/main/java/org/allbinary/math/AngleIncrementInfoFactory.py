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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AngleIncrementInfoFactory(object):
    instance = None

    def _init_fields(self):
        self.angleIncrementInfo = [None] * (int(AngleFactory.getInstance().TOTAL_ANGLE))

    def __init__(self):
        AngleIncrementInfoFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AngleIncrementInfoFactory.instance
    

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

