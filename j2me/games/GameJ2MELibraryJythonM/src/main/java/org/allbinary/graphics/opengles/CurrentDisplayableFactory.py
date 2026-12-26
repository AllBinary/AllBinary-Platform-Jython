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
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CurrentDisplayableFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.game.displayable.canvas.NullDisplayable import NullDisplayable
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.commonStrings = CommonStrings.getInstance()
        self.canvasStrings = CanvasStrings.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.SET_DISPLAYABLE = "setDisplayable"
        self.SET_RUNNABLE = "setRunnable"
        self.CLEAR_RUNNABLE = "clearRunnable"
        self.SET_USED_RUNNABLE = "setUsedRunnable"
        self.RUNNABLE = "Runnable: "
        self.RUNNABLE_WAS_ALREADY_IN_USE = "Runnable was already in use: "
        self.DEFAULT_CHILD_NAME_LIST = BasicArrayListD()
        self.displayable = NullDisplayable.getInstance()
        self.openGlReadydisplayable = NullDisplayable.getInstance()
        self.runnable = NullWaitGameRunnable.getInstance()
        self.usedRunnable = NullWaitGameRunnable.getInstance()
    

    @staticmethod
    def getInstance():
        return CurrentDisplayableFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        CurrentDisplayableFactory._init_fields(self)
        self.DEFAULT_CHILD_NAME_LIST.add(self.canvasStrings.ABOUT)
        self.DEFAULT_CHILD_NAME_LIST.add(self.canvasStrings.OPTIONS)
        self.DEFAULT_CHILD_NAME_LIST.add(GameInputMappingCanvas.NAME)
        self.DEFAULT_CHILD_NAME_LIST.add(GameInputMappingInstructionsCanvas.NAME)
        self.DEFAULT_CHILD_NAME_LIST.add(HighScoresCanvas.NAME)
    

    @java_hints(displayable="MyCanvas")
    def setMyCanvas(self, displayable):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if isinstance(self.displayable, MyCanvas):
            if displayable.hasChild(self.displayable):
                PreLogUtil.put(unicode(StringMaker().append("Child Displayable is already set for: ").append(self.stringUtil.toString(displayable))), self, self.SET_DISPLAYABLE)
                return
        self.setDisplayable(displayable)
    

    @java_hints(displayable="Displayable")
    def setDisplayable(self, displayable):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        self.displayable = displayable
        self.setOpenGlReadydisplayable(displayable)
    

    @java_hints(openGlReadydisplayable="Displayable")
    def setOpenGlReadydisplayable(self, openGlReadydisplayable):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        self.openGlReadydisplayable = openGlReadydisplayable
        self.update()
    

    def getOpenGlReadydisplayable(self):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        return self.openGlReadydisplayable
    

    @java_hints(runnable="GameRunnable")
    def setRunnable(self, runnable):
        from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        PreLogUtil.put(unicode(StringMaker().append(self.RUNNABLE).append(self.stringUtil.toString(runnable))), self, self.SET_RUNNABLE)
        self.runnable = runnable
        if self.usedRunnable is not self.runnable:
            self.update()
        else:
            PreLogUtil.put(unicode(StringMaker().append(self.RUNNABLE_WAS_ALREADY_IN_USE).append(self.stringUtil.toString(runnable))), self, self.SET_RUNNABLE)
    

    def clearRunnable(self):
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.thread.NullRunnable import NullRunnable
        PreLogUtil.put(unicode(StringMaker().append(self.RUNNABLE).append(self.stringUtil.toString(NullRunnable.getInstance()))), self, self.CLEAR_RUNNABLE)
        self.setUsedRunnable(NullWaitGameRunnable.getInstance())
    

    def update(self):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.GraphicsStrings import GraphicsStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.thread.NullRunnable import NullRunnable
        with java_monitor(self):
            commonSeps = CommonSeps.getInstance()
            features = Features.getInstance()
            stringMaker = StringMaker()
            stringMaker.append(self.stringUtil.toString(self.openGlReadydisplayable))
            if SWTUtil.isSWT and not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
                PreLogUtil.put(unicode(stringMaker.append(commonSeps.SPACE).append(SWTUtil.SWT).append(commonSeps.SPACE).append(self.RUNNABLE).append(self.stringUtil.toString(NullRunnable.getInstance()))), self, self.commonStrings.UPDATE)
                self.setUsedRunnable(NullWaitGameRunnable.getInstance())
            elif java_predicate(J2MEUtil, "isHTML"):
                PreLogUtil.put(unicode(stringMaker.append(commonSeps.SPACE).append(GraphicsStrings.getInstance().HTML).append(commonSeps.SPACE).append(self.RUNNABLE).append(self.stringUtil.toString(self.runnable))), self, self.commonStrings.UPDATE)
                self.setUsedRunnable(self.runnable)
            elif isinstance(self.openGlReadydisplayable, DemoCanvas) or isinstance(self.openGlReadydisplayable, AllBinaryGameCanvas) or features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL):
                PreLogUtil.put(unicode(stringMaker.append(commonSeps.SPACE).append(unicode(OpenGLFeatureFactory.getInstance().OPENGL)).append(commonSeps.SPACE).append(self.RUNNABLE).append(self.stringUtil.toString(self.runnable))), self, self.commonStrings.UPDATE)
                self.setUsedRunnable(self.runnable)
            else:
                PreLogUtil.put(unicode(stringMaker.append(self.RUNNABLE).append(self.stringUtil.toString(NullRunnable.getInstance()))), self, self.commonStrings.UPDATE)
                self.setUsedRunnable(NullWaitGameRunnable.getInstance())
    

    def getDisplayable(self):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        return self.displayable
    

    def getUsedRunnable(self):
        from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable
        return self.usedRunnable
    

    @java_hints(usedRunnable="GameRunnable")
    def setUsedRunnable(self, usedRunnable):
        from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        PreLogUtil.put(unicode(StringMaker().append(self.RUNNABLE).append(self.stringUtil.toString(self.runnable)).append(CommonSeps.getInstance().COLON_SEP).append(self.stringUtil.toString(usedRunnable))), self, self.SET_USED_RUNNABLE)
        self.usedRunnable = usedRunnable
# from javax.microedition.lcdui.Displayable import Displayable
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
# from org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
# from org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
# from org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable
# from org.allbinary.game.displayable.canvas.NullDisplayable import NullDisplayable
# from org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
# from org.allbinary.game.layer.SWTUtil import SWTUtil
# from org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
# from org.allbinary.graphics.GraphicsStrings import GraphicsStrings
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.NullRunnable import NullRunnable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _CurrentDisplayableFactory_instance():
    return CurrentDisplayableFactory()

lazy_static(CurrentDisplayableFactory, "instance", _CurrentDisplayableFactory_instance)

