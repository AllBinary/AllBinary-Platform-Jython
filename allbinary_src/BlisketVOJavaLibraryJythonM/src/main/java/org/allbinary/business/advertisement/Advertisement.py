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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.advertisement.AdvertisementInterface import AdvertisementInterface


class Advertisement(AdvertisementInterface):

    def _init_fields(self):
        if "artist" not in vars(self): self.artist = None
        if "artistLink" not in vars(self): self.artistLink = None
        if "title" not in vars(self): self.title = None
        if "dateAdded" not in vars(self): self.dateAdded = None
        if "directory" not in vars(self): self.directory = None
        if "framedLink" not in vars(self): self.framedLink = None
        if "rank" not in vars(self): self.rank = 0
        if "listPrice" not in vars(self): self.listPrice = None
        if "ourPrice" not in vars(self): self.ourPrice = None
        if "image" not in vars(self): self.image = None
        if "product" not in vars(self): self.product = None
        if "thumbnail" not in vars(self): self.thumbnail = None
        if "displayInBrowserContraintsInterface" not in vars(self): self.displayInBrowserContraintsInterface = None
    

    def __init__(self):
        Advertisement._init_fields(self)
        self.displayInBrowserContraintsInterface = None
    

    def getArtist(self):
        return self.artist
    

    @java_hints(artist="str")
    def setArtist(self, artist):
        self.artist = artist
    

    def getArtistLink(self):
        return self.artistLink
    

    @java_hints(artistLink="str")
    def setArtistLink(self, artistLink):
        self.artistLink = artistLink
    

    def getTitle(self):
        return self.title
    

    @java_hints(title="str")
    def setTitle(self, title):
        self.title = title
    

    def getDateAdded(self):
        return self.dateAdded
    

    @java_hints(dateAdded="str")
    def setDateAdded(self, dateAdded):
        self.dateAdded = dateAdded
    

    def getDirectory(self):
        return self.directory
    

    @java_hints(directory="str")
    def setDirectory(self, directory):
        self.directory = directory
    

    def getFramedLink(self):
        return self.framedLink
    

    @java_hints(framedLink="str")
    def setFramedLink(self, framedLink):
        self.framedLink = framedLink
    

    def getListPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.listPrice
    

    @java_hints(listPrice="Money")
    def setListPrice(self, listPrice):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.listPrice = listPrice
    

    def getOurPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.ourPrice
    

    @java_hints(ourPrice="Money")
    def setOurPrice(self, ourPrice):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.ourPrice = ourPrice
    

    def getRank(self):
        return self.rank
    

    @java_hints(rank="int")
    def setRank(self, rank):
        self.rank = rank
    

    def getImage(self):
        from ab.org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
        return self.image
    

    @java_hints(image="AdvertisementImageInterface")
    def setImage(self, image):
        from ab.org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
        self.image = image
    

    def getProduct(self):
        from ab.org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
        return self.product
    

    @java_hints(product="AdvertisementProductInterface")
    def setProduct(self, product):
        from ab.org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
        self.product = product
    

    def getThumbnail(self):
        from ab.org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
        return self.thumbnail
    

    @java_hints(thumbnail="AdvertisementThumbnailInterface")
    def setThumbnail(self, thumbnail):
        from ab.org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
        self.thumbnail = thumbnail
    

    def getDisplayInBrowserContraintsInterface(self):
        from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface
        return self.displayInBrowserContraintsInterface
# from org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
# from org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
# from org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface


