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



class InputProcessor(object):

    def _init_fields(self):
        self.gameInputStrings = GameInputStrings.getInstance()

    def __init__(self):
        InputProcessor._init_fields(self)
    

    def keyPressedByDevice(self, keyCode, deviceId):
        pass
    

    def keyReleasedByDevice(self, canvas, keyCode, deviceId):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        pass
# from javax.microedition.lcdui.Canvas import Canvas
from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings


