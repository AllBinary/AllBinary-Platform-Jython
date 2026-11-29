# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable


@java_inherited_overloads
class NullWaitGameRunnable(GameRunnable):
    instance = None

    def __init__(self):
        super(NullWaitGameRunnable, self).__init__()
    

    @staticmethod
    def getInstance():
        return NullWaitGameRunnable.instance


def _NullWaitGameRunnable_instance():
    return NullWaitGameRunnable()

lazy_static(NullWaitGameRunnable, "instance", _NullWaitGameRunnable_instance)

