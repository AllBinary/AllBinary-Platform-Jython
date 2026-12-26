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
# package org.allbinary.game.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.resource.FeaturedResourceFactory import FeaturedResourceFactory


@java_inherited_overloads
class FeaturedResourceRelativeRelationshipFactory(FeaturedResourceFactory):
    INSTANCE = None
    def _java_defaults(self):
        vars(self).setdefault("basicArrayListUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        FeaturedResourceRelativeRelationshipFactory._java_defaults(self)
        super(FeaturedResourceRelativeRelationshipFactory, self).__init__()
        FeaturedResourceRelativeRelationshipFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FeaturedResourceRelativeRelationshipFactory.INSTANCE
    

    # throws Exception
    @java_hints(resource="str", layer="AllBinaryLayer")
    def getRelativeRelationshipList(self, resource, layer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        featureReleaseList = self.getList()
        size = self.getList().size()
        for index in range(0, size):
            featureInterface = featureReleaseList.objectArray[index]
            if java_predicate(featureInterface, "isFeature"):
                list_ = featureInterface.getResourceRelativeRelationshipList(resource)
                if list_ is not self.basicArrayListUtil.getImmutableInstance():
                    return self.duplicate(list_, layer)
        raise Exception(unicode(StringMaker().append("Not available for current feature selection or Resource: ").append(resource)))
    

    # throws Exception
    @java_hints(list_="BasicArrayList", layer="AllBinaryLayer")
    def duplicate(self, list_, layer):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.relationship.RelativeLayerRelationship import RelativeLayerRelationship
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        pointFactory = PointFactory.getInstance()
        newList = BasicArrayListD()
        size = list_.size()
        for index in range(0, size):
            relativeRelationship = list_.objectArray[index]
            newList.add(RelativeLayerRelationship(layer, pointFactory.createXY(relativeRelationship.getX(), relativeRelationship.getY()), BasicArrayListUtil.getInstance().getImmutableInstance()))
        return newList
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.relationship.RelativeLayerRelationship import RelativeLayerRelationship
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _FeaturedResourceRelativeRelationshipFactory_INSTANCE():
    return FeaturedResourceRelativeRelationshipFactory()

lazy_static(FeaturedResourceRelativeRelationshipFactory, "INSTANCE", _FeaturedResourceRelativeRelationshipFactory_INSTANCE)

