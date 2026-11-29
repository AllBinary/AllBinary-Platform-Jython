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
# package org.allbinary.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals



class AllMotionRecognizer(object):
    index = 0

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
    

    def __init__(self):
        AllMotionRecognizer._init_fields(self)
        self.id = ((setattr(AllMotionRecognizer, "index", AllMotionRecognizer.index + 1) or AllMotionRecognizer.index) - 1)
    

    # throws Exception
    def processStartMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    def processEndMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    def processDraggedMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    def processMovedMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    # throws Exception
    def processScrolledMotionEvent(self, x, y, deviceId, modifiers):
        pass
    

    def getId(self):
        return self.id


