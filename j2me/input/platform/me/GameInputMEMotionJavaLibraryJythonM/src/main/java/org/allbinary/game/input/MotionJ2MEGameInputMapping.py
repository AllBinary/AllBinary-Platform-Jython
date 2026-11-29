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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.J2MEGameInputMapping import J2MEGameInputMapping


@java_inherited_overloads
class MotionJ2MEGameInputMapping(J2MEGameInputMapping):

    def __init__(self):
        super(MotionJ2MEGameInputMapping, self).__init__()
    

    def getDefault(self):
        from ab.org.allbinary.game.input.MotionJ2MEDefaultGameInputMapping import MotionJ2MEDefaultGameInputMapping
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        return MotionJ2MEDefaultGameInputMapping().getInputMapping()
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping


