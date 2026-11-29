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
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.advertisement.GameAdStateBase import GameAdStateBase
from ab.org.allbinary.input.event.VirtualKeyboardEventListenerInterface import VirtualKeyboardEventListenerInterface


@java_inherited_overloads
class GameAdState(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameAdStateBase, VirtualKeyboardEventListenerInterface))
    

    def __init__(self, adConfiguration):
        from ab.org.allbinary.business.advertisement.AdConfiguration import AdConfiguration
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        super(GameAdState, self).__init__(adConfiguration)
        VirtualKeyboardEventHandler.getInstance().addListenerInterface(self)
    

    # throws Exception
    def onVirtualKeyboardEvent(self, virtualKeyboardEvent):
        from ab.org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
        pass
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        java_super_call(super(GameAdState, self), "onEvent", eventObject)
# from org.allbinary.business.advertisement.AdConfiguration import AdConfiguration
# from org.allbinary.input.event.VirtualKeyboardEvent import VirtualKeyboardEvent
# from org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


