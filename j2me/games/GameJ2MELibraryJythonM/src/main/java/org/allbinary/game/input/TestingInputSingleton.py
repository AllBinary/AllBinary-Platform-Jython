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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
from ab.org.allbinary.game.input.GameInputInterface import GameInputInterface


@java_inherited_overloads
class TestingInputSingleton(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryGameLayer, GameInputInterface))
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("inputProcessorArray", None)
        vars(self).setdefault("testInputPaintable", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.inputProcessorArray = [None] * (InputFactory.getInstance().MAX)
        self.testInputPaintable = NullPaintable.getInstance()
    

    @staticmethod
    def getInstance():
        return TestingInputSingleton.instance
    

    def __init__(self):
        TestingInputSingleton._java_defaults(self)
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.view.ViewPosition import ViewPosition
        super(TestingInputSingleton, self).__init__(StringUtil.getInstance().EMPTY_STRING, RectangleFactory.SINGLETON, ViewPosition.getInstanceD())
        TestingInputSingleton._init_fields(self)
        GameInputProcessorUtil.init(self.inputProcessorArray)
    

    def initInputProcessors(self):
        pass
    

    @java_hints(aTestInputInterface="TestInputInterface")
    def initInputProcessorsForTestInput(self, aTestInputInterface):
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        testInputInterface = aTestInputInterface
        self.testInputPaintable = testInputInterface
        _java_listener_owner = self
        class _JavaListenerN66481(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.up()
        self.inputProcessorArray.__setitem__(Canvas.UP, _JavaListenerN66481()
            )
        _java_listener_owner = self
        class _JavaListenerN66629(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.down()
        self.inputProcessorArray.__setitem__(Canvas.DOWN, _JavaListenerN66629()
            )
        _java_listener_owner = self
        class _JavaListenerN66777(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.left()
        self.inputProcessorArray.__setitem__(Canvas.LEFT, _JavaListenerN66777()
            )
        _java_listener_owner = self
        class _JavaListenerN66925(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.right()
        self.inputProcessorArray.__setitem__(Canvas.RIGHT, _JavaListenerN66925()
            )
        _java_listener_owner = self
        class _JavaListenerN67073(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.strafeLeft()
        self.inputProcessorArray.__setitem__(Canvas.KEY_NUM7, _JavaListenerN67073()
            )
        _java_listener_owner = self
        class _JavaListenerN67221(GameInputProcessor):
            
            

            # throws Exception
            @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
            def processEvent(self, allbinaryLayerManager, gameKeyEvent):
                from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                testInputInterface.strafeRight()
        self.inputProcessorArray.__setitem__(Canvas.KEY_NUM9, _JavaListenerN67221()
            )
        GameInputProcessorUtil.init(self.inputProcessorArray)
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", list_="BasicArrayList")
    def processInputList(self, allbinaryLayerManager, list_):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            key = 0
            gameKeyEvent = None
            size = list_.size()
            for index in range(0, size):
                gameKeyEvent = (list_.objectArray[index])
                key = gameKeyEvent.getKey()
                self.inputProcessorArray[key].processEvent(allbinaryLayerManager, GameKeyEvent.NONE)
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager")
    def processInput(self, allbinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        with java_monitor(self.lockObject):
            self.processInputList(allbinaryLayerManager, self.getGameKeyEventList())
            self.getGameKeyEventList().clear()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.testInputPaintable.paint(graphics)
    

    def implmentsGameInputInterface(self):
        return True
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.view.ViewPosition import ViewPosition
from ab.org.allbinary.game.input.InputFactory import InputFactory


def _TestingInputSingleton_instance():
    return TestingInputSingleton()

lazy_static(TestingInputSingleton, "instance", _TestingInputSingleton_instance)

