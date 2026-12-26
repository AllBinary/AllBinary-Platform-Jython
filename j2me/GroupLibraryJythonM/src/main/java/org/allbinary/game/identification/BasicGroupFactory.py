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
# package org.allbinary.game.identification

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicGroupFactory(object):
    instance = None

    def _init_fields(self):
        self.NAME = "GROUP_NAME"
        self.NO_SUCH_GROUP = "No Such Group: "
        self.GOOD = Group("Good Guys", ((int(0) + 32768) % 65536 - 32768))
        self.ENEMY = Group("Bad Guys", ((int(1) + 32768) % 65536 - 32768))
        self.ENEMY_ON_LEVEL = Group("Bad Guys on Level", ((int(2) + 32768) % 65536 - 32768))
        self.NONE = Group("Not On A Team", ((int(3) + 32768) % 65536 - 32768))
        self.GOOD_ARRAY = [self.GOOD]
        self.ENEMY_ARRAY = [self.ENEMY]
        self.ENEMY_ON_LEVEL_ARRAY = [self.ENEMY, self.ENEMY_ON_LEVEL]
        self.NONE_ARRAY = [self.NONE]

    def __init__(self):
        BasicGroupFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if BasicGroupFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            BasicGroupFactory.instance = BasicGroupFactory()
        return BasicGroupFactory.instance
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.game.identification.Group import Group


def _BasicGroupFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(BasicGroupFactory, "instance", _BasicGroupFactory_instance)

