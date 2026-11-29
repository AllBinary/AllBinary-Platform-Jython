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
# package org.allbinary.android.input.motion.api5

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.input.motion.GameInputMotionInfo import GameInputMotionInfo


@java_inherited_overloads
class GameInputMotionInfoAPI5(GameInputMotionInfo):
    instance = None
    

    @staticmethod
    def getInstance():
        return GameInputMotionInfoAPI5.instance
    

    def __init__(self):
        super(GameInputMotionInfoAPI5, self).__init__(2147483647, 10)


def _GameInputMotionInfoAPI5_instance():
    return GameInputMotionInfoAPI5()

lazy_static(GameInputMotionInfoAPI5, "instance", _GameInputMotionInfoAPI5_instance)

