# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.android.activity

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.android.app.Activity import Activity
from ab.org.allbinary.android.GenericMotionEventVerifyInterface import GenericMotionEventVerifyInterface
from ab.org.allbinary.game.configuration.event.GameFeatureListenerInterface import GameFeatureListenerInterface
from ab.org.allbinary.game.configuration.event.GameInitializedListenerInterface import GameInitializedListenerInterface
from ab.org.allbinary.android.activity.SimpleProgressActivityInterface import SimpleProgressActivityInterface
from ab.org.allbinary.android.activity.KeyInputViewCompositeInterface import KeyInputViewCompositeInterface


@java_inherited_overloads
class MidletActivityBase(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Activity, GameFeatureListenerInterface, GameInitializedListenerInterface, SimpleProgressActivityInterface, KeyInputViewCompositeInterface, GenericMotionEventVerifyInterface))

    def __init__(self):
        super(MidletActivityBase, self).__init__()
    

    def onGameFeatureChange(self, gameFeatureEvent):
        from ab.org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
        pass
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        pass
    

    def onGameInitialized(self, gameInitializedEvent):
        from ab.org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
        pass
    

    # throws Exception
    def onSetProgress(self, value, text):
        pass
    

    # throws Exception
    def onDismissProgress(self, animationSequence):
        pass
    

    # throws Exception
    def onShowProgress(self, indeterminate, animationSequence):
        pass
    

    def getRootView(self):
        from ab.android.view.View import View
        raise RuntimeError()
    

    def getView(self):
        from ab.android.view.View import View
        raise RuntimeError()
    

    def setKeyInputView(self, keyInputView):
        from ab.android.view.View import View
        pass
    

    def onGenericMotionEvent(self, event):
        from ab.android.view.MotionEvent import MotionEvent
        raise RuntimeError()
# from android.view.MotionEvent import MotionEvent
# from android.view.View import View
# from org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
# from org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


