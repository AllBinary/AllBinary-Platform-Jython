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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.motion.button.ReleaseHelper import ReleaseHelper


@java_inherited_overloads
class MultitouchReleaseHelper(ReleaseHelper):
    

    def __init__(self, touchButtonRecognizer):
        super(MultitouchReleaseHelper, self).__init__(touchButtonRecognizer)
    

    # throws Exception
    def release(self, touchButtonInput, deviceId):
        from ab.org.allbinary.input.motion.button.CancelTouchButtonInputFactory import CancelTouchButtonInputFactory
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        cancelTouchButtonInput = CancelTouchButtonInputFactory.getInstance().getCancel(touchButtonInput)
        nextTouchButtonInput = None
        gameKeyEvent = None
        for index in range(self.touchButtonRecognizer.currentlyPressedTouchButtonSingleton.size() - 1, 0 - 1, -1):
            nextTouchButtonInput = self.touchButtonRecognizer.currentlyPressedTouchButtonSingleton.get(index)
            if cancelTouchButtonInput == nextTouchButtonInput:
                gameKeyEvent = nextTouchButtonInput.getGameKeyEvent()
                self.touchButtonRecognizer.upGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.touchButtonRecognizer.upGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
                self.touchButtonRecognizer.currentlyPressedTouchButtonSingleton.removeAt(index)
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent


