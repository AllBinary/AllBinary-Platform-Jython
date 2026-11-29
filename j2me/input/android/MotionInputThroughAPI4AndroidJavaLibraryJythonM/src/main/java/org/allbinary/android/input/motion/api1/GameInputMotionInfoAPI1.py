# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion.api1

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.input.motion.GameInputMotionInfo import GameInputMotionInfo


@java_inherited_overloads
class GameInputMotionInfoAPI1(GameInputMotionInfo):
    instance = None
    

    @staticmethod
    def getInstance():
        return GameInputMotionInfoAPI1.instance
    

    def __init__(self):
        super(GameInputMotionInfoAPI1, self).__init__(4, 1)


def _GameInputMotionInfoAPI1_instance():
    return GameInputMotionInfoAPI1()

lazy_static(GameInputMotionInfoAPI1, "instance", _GameInputMotionInfoAPI1_instance)

