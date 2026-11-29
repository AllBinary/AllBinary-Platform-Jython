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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals



class GameEventHandlerUtil(object):
    

    @staticmethod
    def removeAllListeners():
        from ab.org.allbinary.android.input.motion.GameInputMotionEventProcessorFactory import GameInputMotionEventProcessorFactory
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        BasicMotionGesturesHandler.getInstance().removeAllListeners()
        GameKeyEventHandler.getInstance().removeAllListeners()
        GameInputMotionEventProcessorFactory.getInstance().addListener()
# from org.allbinary.android.input.motion.GameInputMotionEventProcessorFactory import GameInputMotionEventProcessorFactory
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler


