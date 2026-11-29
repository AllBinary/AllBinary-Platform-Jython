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
# package org.allbinary.game.ai

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface


@java_inherited_overloads
class BasicAI(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ArtificialIntelligence, GameKeyEventSourceInterface))
    AI_VISITOR = None
    ID = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("ownerLayerInterface", None)
        vars(self).setdefault("gameInput", None)
        vars(self).setdefault("lastKey", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        if "ownerLayerInterface" not in vars(self): self.ownerLayerInterface = None
        if "gameInput" not in vars(self): self.gameInput = None
        self.lastKey = -1
    

    def __init__(self, ownerLayerInterface, gameInput):
        BasicAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(BasicAI, self).__init__()
        BasicAI._init_fields(self)
        self.ownerLayerInterface = ownerLayerInterface
        self.gameInput = gameInput
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def processKeyAI(self, key):
        if key != -1:
            self.gameInput.add(self.gameKeyEventFactory.getInstanceForKey(self, key))
    

    def setLastKey(self, lastKey):
        self.lastKey = lastKey
    

    def getLastKey(self):
        return self.lastKey
    

    def getOwnerLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.ownerLayerInterface
    

    def getGameInput(self):
        from ab.org.allbinary.game.input.GameInput import GameInput
        return self.gameInput
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    def toString(self):
        from ab.org.allbinary.game.displayable.canvas.CanvasUtil import CanvasUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append(self.getName())
        stringBuffer.append(" LastKey: ")
        stringBuffer.append(CanvasUtil.getKeyName(self.getLastKey()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getSourceId(self):
        return 1
# from org.allbinary.game.displayable.canvas.CanvasUtil import CanvasUtil
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _BasicAI_AI_VISITOR():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(2)

lazy_static(BasicAI, "AI_VISITOR", _BasicAI_AI_VISITOR)

def _BasicAI_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(1)

lazy_static(BasicAI, "ID", _BasicAI_ID)

