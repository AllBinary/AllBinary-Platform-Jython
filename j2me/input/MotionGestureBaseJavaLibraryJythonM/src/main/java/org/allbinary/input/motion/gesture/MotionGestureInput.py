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
# package org.allbinary.input.motion.gesture

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class MotionGestureInput(Input):
    

    def __init__(self, id, name):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        super(MotionGestureInput, self).__init__(id, name)
        inputFactory = InputFactory.getInstance()
        inputFactory.add(self.getId(), self)
# from org.allbinary.game.input.InputFactory import InputFactory


