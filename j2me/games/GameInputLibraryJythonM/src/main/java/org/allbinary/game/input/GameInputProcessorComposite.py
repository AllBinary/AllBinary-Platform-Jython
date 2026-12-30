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
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class GameInputProcessorComposite(PlayerGameInput):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("name", None)
        vars(self).setdefault("gameInputProcessorInterface", None)
        vars(self).setdefault("NAME_LABEL", None)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "gameInputProcessorInterface" not in vars(self): self.gameInputProcessorInterface = None
        self.NAME_LABEL = " GameInputProcessorInterface: "
    

    @java_hints(name="str", gameInputProcessorInterface="GameInputProcessorInterface")
    def __init__(self, name, gameInputProcessorInterface):
        GameInputProcessorComposite._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(GameInputProcessorComposite, self).__init__(BasicArrayListD(), BasicArrayListD(), -1)
        GameInputProcessorComposite._init_fields(self)
        self.name = name
        self.gameInputProcessorInterface = gameInputProcessorInterface
    

    def update(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            try:
                list_ = self.getGameKeyEventList()
                self.gameInputProcessorInterface.onInput(list_)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(java_super_call(super(GameInputProcessorComposite, self), "toString")).append(self.NAME_LABEL).append(self.name))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


