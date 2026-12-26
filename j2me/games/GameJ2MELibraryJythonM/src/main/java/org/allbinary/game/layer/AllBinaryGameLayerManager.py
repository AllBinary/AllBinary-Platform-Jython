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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


@java_inherited_overloads
class AllBinaryGameLayerManager(AllBinaryLayerManager):
    NULL_ALLBINARY_LAYER_MANAGER = None
    ID = None
    def _java_defaults(self):
        vars(self).setdefault("backgroundBasicColor", None)
        vars(self).setdefault("foregroundBasicColor", None)
        vars(self).setdefault("gameInfo", None)
        vars(self).setdefault("playerGameInputCompositeInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.NullPlayerGameInputComposite import NullPlayerGameInputComposite
        if "backgroundBasicColor" not in vars(self): self.backgroundBasicColor = None
        if "foregroundBasicColor" not in vars(self): self.foregroundBasicColor = None
        if "gameInfo" not in vars(self): self.gameInfo = None
        self.playerGameInputCompositeInterface = NullPlayerGameInputComposite.NULL_PLAYER_GAME_INPUT_COMPOSITE
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if AllBinaryGameLayerManager.NULL_ALLBINARY_LAYER_MANAGER is NullUtil.getInstance().NULL_OBJECT:
            AllBinaryGameLayerManager.NULL_ALLBINARY_LAYER_MANAGER = AllBinaryGameLayerManager(BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE, GameInfo.NONE)
        return AllBinaryGameLayerManager.NULL_ALLBINARY_LAYER_MANAGER
    

    @java_hints(backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor", gameInfo="GameInfo")
    def __init__(self, backgroundBasicColor, foregroundBasicColor, gameInfo):
        AllBinaryGameLayerManager._java_defaults(self)
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.graphics.ItemColorFactory import ItemColorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(AllBinaryGameLayerManager, self).__init__()
        AllBinaryGameLayerManager._init_fields(self)
        self.backgroundBasicColor = backgroundBasicColor
        self.foregroundBasicColor = foregroundBasicColor
        itemColorFactory = ItemColorFactory.getInstance()
        itemColorFactory.INVERT_PAINT = int(self.backgroundBasicColor)
        itemColorFactory.PAINT = int(self.foregroundBasicColor)
        self.gameInfo = gameInfo
    

    def getLayerManager(self):
        return self
    

    def init(self):
        pass
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.backgroundBasicColor
    

    @java_hints(backgroundBasicColor="BasicColor")
    def setBackgroundBasicColor(self, backgroundBasicColor):
        from ab.org.allbinary.graphics.ItemColorFactory import ItemColorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.backgroundBasicColor = backgroundBasicColor
        setattr([_jt0 for _jt0 in (ItemColorFactory.getInstance(),)][0], "INVERT_PAINT", int(self.backgroundBasicColor))
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.foregroundBasicColor
    

    @java_hints(foregroundBasicColor="BasicColor")
    def setForegroundBasicColor(self, foregroundBasicColor):
        from ab.org.allbinary.graphics.ItemColorFactory import ItemColorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.foregroundBasicColor = foregroundBasicColor
        setattr([_jt0 for _jt0 in (ItemColorFactory.getInstance(),)][0], "PAINT", int(self.foregroundBasicColor))
    

    def getGameInfo(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        return self.gameInfo
    

    @java_hints(gameInfo="GameInfo")
    def setGameInfo(self, gameInfo):
        from ab.org.allbinary.game.GameInfo import GameInfo
        self.gameInfo = gameInfo
    

    @java_hints(list_="BasicArrayList")
    def setLayerProcessorList(self, list_):
        from ab.org.allbinary.layer.LayerProcessor import LayerProcessor
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        layerProcessorInterfaceArray = [None] * (list_.size())
        size = len(layerProcessorInterfaceArray)
        for index in range(0, size):
            layerProcessorInterfaceArray[index] = list_.objectArray[index]
        self.setLayerProcessorArray(layerProcessorInterfaceArray)
    

    @java_hints(playerGameInputCompositeInterface="PlayerGameInputCompositeInterface")
    def setPlayerGameInputCompositeInterface(self, playerGameInputCompositeInterface):
        from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
        self.playerGameInputCompositeInterface = playerGameInputCompositeInterface
    

    def getPlayerGameInputCompositeInterface(self):
        from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
        return self.playerGameInputCompositeInterface
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.input.NullPlayerGameInputComposite import NullPlayerGameInputComposite
# from org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
# from org.allbinary.graphics.ItemColorFactory import ItemColorFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.LayerProcessor import LayerProcessor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _AllBinaryGameLayerManager_NULL_ALLBINARY_LAYER_MANAGER():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(AllBinaryGameLayerManager, "NULL_ALLBINARY_LAYER_MANAGER", _AllBinaryGameLayerManager_NULL_ALLBINARY_LAYER_MANAGER)

def _AllBinaryGameLayerManager_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(22)

lazy_static(AllBinaryGameLayerManager, "ID", _AllBinaryGameLayerManager_ID)

