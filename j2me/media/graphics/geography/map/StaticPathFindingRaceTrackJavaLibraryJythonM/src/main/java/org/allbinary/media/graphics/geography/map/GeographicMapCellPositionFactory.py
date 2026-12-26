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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionBaseFactory import GeographicMapCellPositionBaseFactory


@java_inherited_overloads
class GeographicMapCellPositionFactory(GeographicMapCellPositionBaseFactory):
    hashtable = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        GeographicMapCellPositionFactory._java_defaults(self)
        super(GeographicMapCellPositionFactory, self).__init__()
        GeographicMapCellPositionFactory._init_fields(self)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def getInstance(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        commonStrings = CommonStrings.getInstance()
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        geographicMapCellPositionFactoryCanBeNull = GeographicMapCellPositionFactory.hashtable.get(allBinaryTiledLayer.getDataId())
        if geographicMapCellPositionFactoryCanBeNull is None:
            self.logUtil.putF(unicode(StringMaker().append("Creating GeographicMapCellPositionFactory for TileLayer: ").appendint(int(allBinaryTiledLayer.getDataId()))), self, commonStrings.GET_INSTANCE)
            geographicMapCellPositionFactoryCanBeNull = BasicGeographicMapCellPositionFactory(geographicMapInterface)
            GeographicMapCellPositionFactory.hashtable.put(allBinaryTiledLayer.getDataId(), geographicMapCellPositionFactoryCanBeNull)
            return geographicMapCellPositionFactoryCanBeNull
        else:
            self.logUtil.putF(unicode(StringMaker().append("Reusing GeographicMapCellPositionFactory for TileLayer: ").appendint(int(allBinaryTiledLayer.getDataId()))), self, commonStrings.GET_INSTANCE)
            return geographicMapCellPositionFactoryCanBeNull
    

    @staticmethod
    def getHashtable():
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return GeographicMapCellPositionFactory.hashtable
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.ABHashtable import ABHashtable


def _GeographicMapCellPositionFactory_hashtable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().createHashtable()

lazy_static(GeographicMapCellPositionFactory, "hashtable", _GeographicMapCellPositionFactory_hashtable)

