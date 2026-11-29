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
# package org.allbinary.input.motion.gesture.configuration

from __future__ import absolute_import, division, print_function, unicode_literals



class MotionGestureConfiguration(object):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.diagonalMotionGestureAllowed = True
        self.diagonalTolerance = 7
        self.minimumMotionGesture = 9
        self.button = StringUtil.getInstance().EMPTY_STRING
        self.color = BasicColorFactory.getInstance().BLUE
        self.executingActions = True
        self.mouseButtonMask = 0
        self.activeCommands = BasicArrayListD()
    

    def __init__(self):
        MotionGestureConfiguration._init_fields(self)
    

    def addMotionGestureAction(self, list_, commandAction):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        from ab.org.allbinary.input.motion.gesture.MotionGestureToMotionGestureActionAssociation import MotionGestureToMotionGestureActionAssociation
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.activeCommands.add(MotionGestureToMotionGestureActionAssociation(list_, commandAction))
    

    def clearMotionGestureAction(self):
        self.activeCommands.clear()
    

    def getAssociateCommandActionsList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.activeCommands
    

    def isDiagonalMotionGestureAllowed(self):
        return self.diagonalMotionGestureAllowed
    

    def isExecutingActionsAllowed(self):
        return self.executingActions
    

    def setExecutingActionsAllowed(self, executingActionAllowed):
        self.executingActions = executingActionAllowed
    

    def setDiagonalMotionGestureAllowed(self, diagonalMotionGestureAllowed):
        self.diagonalMotionGestureAllowed = diagonalMotionGestureAllowed
    

    def getDiagonalTolerance(self):
        return self.diagonalTolerance
    

    def setDiagonalTolerance(self, diagonalTolerance):
        self.diagonalTolerance = diagonalTolerance
    

    def getMinimumMotionGesture(self):
        return self.minimumMotionGesture
    

    def setMinimumMotionGesture(self, minimumMotionGesture):
        self.minimumMotionGesture = minimumMotionGesture
    

    def getButton(self):
        return self.button
    

    def setButton(self, button):
        self.button = button
    

    def getColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.color
    

    def setColor(self, color):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.color = color
    

    def getMouseButtonMask(self):
        return self.mouseButtonMask
    

    def setMouseButtonMask(self, mouseButtonMask):
        self.mouseButtonMask = mouseButtonMask
# from org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.input.motion.gesture.MotionGestureToMotionGestureActionAssociation import MotionGestureToMotionGestureActionAssociation
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


