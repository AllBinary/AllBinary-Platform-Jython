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

from ab.org.allbinary.game.input.TestInputInterface import TestInputInterface


class TestInputExample(TestInputInterface):

    def _init_fields(self):
        if "testValue" not in vars(self): self.testValue = 0

    def __init__(self):
        TestInputExample._init_fields(self)
    

    def up(self):
        pass
    

    def down(self):
        pass
    

    def left(self):
        self.testValue += 1
    

    def right(self):
        self.testValue -= 1
    

    def strafeLeft(self):
        pass
    

    def strafeRight(self):
        pass
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics


