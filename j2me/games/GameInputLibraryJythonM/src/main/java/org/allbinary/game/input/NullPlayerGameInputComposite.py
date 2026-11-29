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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface


class NullPlayerGameInputComposite(PlayerGameInputCompositeInterface):
    NULL_PLAYER_GAME_INPUT_COMPOSITE = None
    

    def getName(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    # throws Exception
    def processInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    def initInputProcessors(self):
        pass
    

    def getPlayerGameInput(self):
        from ab.org.allbinary.game.input.NoPlayerGameInput import NoPlayerGameInput
        return NoPlayerGameInput.getInstance()
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringUtil import StringUtil


def _NullPlayerGameInputComposite_NULL_PLAYER_GAME_INPUT_COMPOSITE():
    return NullPlayerGameInputComposite()

lazy_static(NullPlayerGameInputComposite, "NULL_PLAYER_GAME_INPUT_COMPOSITE", _NullPlayerGameInputComposite_NULL_PLAYER_GAME_INPUT_COMPOSITE)

