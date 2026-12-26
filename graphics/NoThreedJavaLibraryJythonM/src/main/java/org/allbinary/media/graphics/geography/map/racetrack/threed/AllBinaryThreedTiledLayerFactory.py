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
# package org.allbinary.media.graphics.geography.map.racetrack.threed

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AllBinaryThreedTiledLayerFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return AllBinaryThreedTiledLayerFactory.instance
    

    # throws Exception
    @java_hints(raceTrackInfo="RaceTrackInfo", raceTrackData="RaceTrackData")
    def getInstance_j2(self, raceTrackInfo, raceTrackData):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackInfo import RaceTrackInfo
        raise Exception("No Threed")

    def getInstance(self=None, *args):
        if self is None and not args: return AllBinaryThreedTiledLayerFactory.getInstance_j0()
        implementation = AllBinaryThreedTiledLayerFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AllBinaryThreedTiledLayerFactory)(*args)
        return super(AllBinaryThreedTiledLayerFactory, self).getInstance(*args)
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackData import RaceTrackData
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackInfo import RaceTrackInfo


def _AllBinaryThreedTiledLayerFactory_instance():
    return AllBinaryThreedTiledLayerFactory()

lazy_static(AllBinaryThreedTiledLayerFactory, "instance", _AllBinaryThreedTiledLayerFactory_instance)

