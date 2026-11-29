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
# package org.allbinary.business.advertisement.campaign

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignInterface import AdvertisementCampaignInterface


class AdvertisementCampaign(AdvertisementCampaignInterface):

    def _init_fields(self):
        if "hashMap" not in vars(self): self.hashMap = None
    

    def __init__(self, hashMap):
        from ab.java.util.HashMap import HashMap
        AdvertisementCampaign._init_fields(self)
        self.hashMap = hashMap
    

    def getComponent(self):
        return None
    

    def getName(self):
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        return self.hashMap.get(AdvertisementCampaignData.getInstance().NAME)
    

    def setComponentName(self, name):
        from ab.org.allbinary.business.DynamicObjectData import DynamicObjectData
        self.hashMap.put(DynamicObjectData.NAME, name)
    

    def setName(self, name):
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        self.hashMap.put(AdvertisementCampaignData.getInstance().NAME, name)
    

    def search(self, advertisementSearchInterface):
        from ab.org.allbinary.business.advertisement.AdvertisementsInterface import AdvertisementsInterface
        from ab.org.allbinary.business.advertisement.search.AdvertisementSearchInterface import AdvertisementSearchInterface
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.business.DynamicObjectData import DynamicObjectData
# from org.allbinary.business.advertisement.AdvertisementsInterface import AdvertisementsInterface
# from org.allbinary.business.advertisement.search.AdvertisementSearchInterface import AdvertisementSearchInterface


