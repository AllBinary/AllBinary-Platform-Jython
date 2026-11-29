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



class MotionGestureToMotionGestureActionAssociation(object):

    def _init_fields(self):
        if "list_" not in vars(self): self.list_ = None
        if "motionGestureAction" not in vars(self): self.motionGestureAction = None
    

    def __init__(self, list_, commandAction):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        MotionGestureToMotionGestureActionAssociation._init_fields(self)
        self.list_ = list_
        self.motionGestureAction = commandAction
    

    def getMotionGesture(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
    

    def setMotionGestures(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.list_ = list_
    

    def getCommandAction(self):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        return self.motionGestureAction
    

    def setMotionGestureAction(self, commandAction):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        self.motionGestureAction = commandAction
    

    def isMotionGestureArrayEquals(self, aList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = aList.size()
        if self.list_.size() != size:
            return False
        for i in range(size - 1, 0 - 1, -1):
            if aList.objectArray[i] != self.list_.objectArray[i]:
                return False
        return True
# from org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
# from org.allbinary.util.BasicArrayList import BasicArrayList


