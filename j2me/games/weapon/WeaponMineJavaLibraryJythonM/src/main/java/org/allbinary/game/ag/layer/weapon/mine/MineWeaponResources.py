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
# package org.allbinary.game.ag.layer.weapon.mine

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources


@java_inherited_overloads
class MineWeaponResources(BasicGameResources):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("DROP_TEXT_RESOURCE", None)
        vars(self).setdefault("DROP_RESOURCE", None)
        vars(self).setdefault("DROP_ICON_RESOURCE", None)

    def _init_fields(self):
        self.DROP_TEXT_RESOURCE = "/mine_drop_text_20_by_20.png"
        self.DROP_RESOURCE = "/mine_drop_20_by_20.png"
        self.DROP_ICON_RESOURCE = "/mine_drop_icon_20_by_20.png"
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if MineWeaponResources.instance is NullUtil.getInstance().NULL_OBJECT:
            MineWeaponResources.instance = MineWeaponResources()
        return MineWeaponResources.instance
    

    def __init__(self):
        MineWeaponResources._java_defaults(self)
        super(MineWeaponResources, self).__init__()
        MineWeaponResources._init_fields(self)
        ROOT = "/mine"
        SMALL = "_20_by_20.png"
        MEDIUM = SMALL
        SIZE_FOUR = SMALL
        SIZE_FIVE = SMALL
        SIZE_SIX = SMALL
        SIZE = [SMALL, MEDIUM, SIZE_FOUR, SIZE_FIVE, SIZE_SIX]
        java_super_call(super(MineWeaponResources, self), "init", ROOT, SIZE)
# from org.allbinary.logic.NullUtil import NullUtil


def _MineWeaponResources_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(MineWeaponResources, "instance", _MineWeaponResources_instance)

