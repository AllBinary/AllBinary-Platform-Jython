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
# package org.allbinary.direction

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DirectionFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.NAME = "DIRECTION"
        self.LEFT = Direction(CommonPhoneStrings.getInstance().LEFT, "WEST", 0, 1)
        self.RIGHT = Direction(CommonPhoneStrings.getInstance().RIGHT, "EAST", 1, 0)
        self.DOWN = Direction(CommonPhoneStrings.getInstance().DOWN, "SOUTH", 2, 0)
        self.UP = Direction(CommonPhoneStrings.getInstance().UP, "NORTH", 3, 0)
        if "UP_LEFT" not in vars(self): self.UP_LEFT = None
        if "UP_RIGHT" not in vars(self): self.UP_RIGHT = None
        if "DOWN_LEFT" not in vars(self): self.DOWN_LEFT = None
        if "DOWN_RIGHT" not in vars(self): self.DOWN_RIGHT = None
        self.NOT_BORDERED_WITH = Direction("NOT_BORDERED_WITH", "NOT_BORDERED_WITH", 8, 0)
        self.NO_DIRECTION = Direction("NO_DIRECTION", "NO_DIRECTION", 9, 0)
        self.TOP = Direction("TOP", "TOP", 10, 0)
        self.BOTTOM = Direction("BOTTOM", "BOTTOM", 11, 0)
        self.ALL_DIRECTION = Direction("ALL_DIRECTION", "ALL_DIRECTION", 12, 0)
    

    @staticmethod
    def getInstance():
        return DirectionFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        DirectionFactory._init_fields(self)
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        self.UP_LEFT = Direction("UP LEFT", unicode(stringBuffer.append(self.UP.getOtherName()).append(commonSeps.SPACE).append(self.LEFT.getOtherName())), 4, 0)
        stringBuffer.delete(0, stringBuffer.length())
        self.UP_RIGHT = Direction("UP RIGHT", unicode(stringBuffer.append(self.UP.getOtherName()).append(commonSeps.SPACE).append(self.RIGHT.getOtherName())), 5, 0)
        stringBuffer.delete(0, stringBuffer.length())
        self.DOWN_LEFT = Direction("DOWN LEFT", unicode(stringBuffer.append(self.DOWN.getOtherName()).append(commonSeps.SPACE).append(self.LEFT.getOtherName())), 6, 0)
        stringBuffer.delete(0, stringBuffer.length())
        self.DOWN_RIGHT = Direction("DOWN RIGHT", unicode(stringBuffer.append(self.DOWN.getOtherName()).append(commonSeps.SPACE).append(self.RIGHT.getOtherName())), 7, 0)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.direction.Direction import Direction


def _DirectionFactory_instance():
    return DirectionFactory()

lazy_static(DirectionFactory, "instance", _DirectionFactory_instance)

