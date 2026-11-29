# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.layer.drop

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlacedLayerFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.list_ = BasicArrayListD()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        PlacedLayerFactory._init_fields(self)
    

    def clear(self):
        self.list_.clear()
    

    @staticmethod
    def getInstance():
        return PlacedLayerFactory.instance
    

    def getSize(self):
        return self.list_.size()
    

    def getRandomInstance(self):
        from ab.org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface
        return self.basicArrayListUtil.getRandom(self.list_)
    

    def add(self, layerInterfaceFactoryInterface):
        from ab.org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface
        self.list_.add(layerInterfaceFactoryInterface)
# from org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _PlacedLayerFactory_instance():
    return PlacedLayerFactory()

lazy_static(PlacedLayerFactory, "instance", _PlacedLayerFactory_instance)

