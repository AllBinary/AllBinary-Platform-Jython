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
# package org.allbinary.game.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameLevelDisplayChangeEventListenersFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()

    def __init__(self):
        GameLevelDisplayChangeEventListenersFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameLevelDisplayChangeEventListenersFactory.instance
    

    @java_hints(displayChangeEventListener="DisplayChangeEventListener")
    def add(self, displayChangeEventListener):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
        self.list_.add(displayChangeEventListener)
        DisplayChangeEventHandler.getInstance().addListenerInterface(displayChangeEventListener)
    

    def clear(self):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
        from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
        displayChangeEventHandler = DisplayChangeEventHandler.getInstance()
        displayChangeEventListener = None
        index = self.list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            displayChangeEventListener = self.list_.objectArray[index]
            displayChangeEventHandler.removeListener(displayChangeEventListener)
        self.list_.clear()
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
# from org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GameLevelDisplayChangeEventListenersFactory_instance():
    return GameLevelDisplayChangeEventListenersFactory()

lazy_static(GameLevelDisplayChangeEventListenersFactory, "instance", _GameLevelDisplayChangeEventListenersFactory_instance)

