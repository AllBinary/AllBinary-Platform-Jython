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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.javax.microedition.lcdui.ItemCommandListener import ItemCommandListener


class GameFeatureItemCommandListener(ItemCommandListener):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "gameOptionsForm" not in vars(self): self.gameOptionsForm = None
    

    @java_hints(gameOptionsForm="GameOptionsForm")
    def __init__(self, gameOptionsForm):
        from ab.org.allbinary.game.configuration.GameOptionsForm import GameOptionsForm
        GameFeatureItemCommandListener._init_fields(self)
        self.gameOptionsForm = gameOptionsForm
    

    @java_hints(command="Command", item="Item")
    def commandAction(self, command, item):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.Item import Item
        from ab.org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
        from ab.org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.midlet.MidletStrings import MidletStrings
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            itemLabel = item.getLabel()
            self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().ITEM_LABEL).append(itemLabel)), self, MidletStrings.getInstance().COMMAND_ACTION)
            if isinstance(item, GameConfigurationGauge):
                GameConfigurationUtil.getInstance().change(self.gameOptionsForm, item)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, MidletStrings.getInstance().COMMAND_ACTION, e)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.Item import Item
# from org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
# from org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
# from org.allbinary.game.configuration.GameOptionsForm import GameOptionsForm
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.midlet.MidletStrings import MidletStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


