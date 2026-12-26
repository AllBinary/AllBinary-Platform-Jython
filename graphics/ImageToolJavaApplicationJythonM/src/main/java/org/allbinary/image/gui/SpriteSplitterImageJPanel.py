# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessedVisitor import ImageProcessedVisitor
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class SpriteSplitterImageJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessedVisitor))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("imageStrings", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("result", None)
        vars(self).setdefault("generateJButton", None)
        vars(self).setdefault("heightReductionTextField", None)
        vars(self).setdefault("increaseHeightTextField", None)
        vars(self).setdefault("increaseWidthTextField", None)
        vars(self).setdefault("jLabel1", None)
        vars(self).setdefault("jLabel2", None)
        vars(self).setdefault("jLabel3", None)
        vars(self).setdefault("jLabel4", None)
        vars(self).setdefault("jLabel5", None)
        vars(self).setdefault("jLabel6", None)
        vars(self).setdefault("jLabel7", None)
        vars(self).setdefault("jLabel8", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jPanel2", None)
        vars(self).setdefault("spriteTypeJComboBox", None)
        vars(self).setdefault("totalAnimationsJComboBox", None)
        vars(self).setdefault("totalFramesJComboBox", None)
        vars(self).setdefault("widthReductionTextField", None)
        vars(self).setdefault("writeOverOriginalJCheckBox", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageStrings import ImageStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.imageStrings = ImageStrings.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "result" not in vars(self): self.result = None
        if "generateJButton" not in vars(self): self.generateJButton = None
        if "heightReductionTextField" not in vars(self): self.heightReductionTextField = None
        if "increaseHeightTextField" not in vars(self): self.increaseHeightTextField = None
        if "increaseWidthTextField" not in vars(self): self.increaseWidthTextField = None
        if "jLabel1" not in vars(self): self.jLabel1 = None
        if "jLabel2" not in vars(self): self.jLabel2 = None
        if "jLabel3" not in vars(self): self.jLabel3 = None
        if "jLabel4" not in vars(self): self.jLabel4 = None
        if "jLabel5" not in vars(self): self.jLabel5 = None
        if "jLabel6" not in vars(self): self.jLabel6 = None
        if "jLabel7" not in vars(self): self.jLabel7 = None
        if "jLabel8" not in vars(self): self.jLabel8 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jPanel2" not in vars(self): self.jPanel2 = None
        if "spriteTypeJComboBox" not in vars(self): self.spriteTypeJComboBox = None
        if "totalAnimationsJComboBox" not in vars(self): self.totalAnimationsJComboBox = None
        if "totalFramesJComboBox" not in vars(self): self.totalFramesJComboBox = None
        if "widthReductionTextField" not in vars(self): self.widthReductionTextField = None
        if "writeOverOriginalJCheckBox" not in vars(self): self.writeOverOriginalJCheckBox = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        SpriteSplitterImageJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(SpriteSplitterImageJPanel, self).__init__()
        SpriteSplitterImageJPanel._init_fields(self)
        self.initComponents()
        self.imageProcessorInput = imageProcessorInput
    

    def process(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.SpriteSplitterUtil import SpriteSplitterUtil
        _java_listener_owner = self
        class _JavaListenerN66637(JavaThread):
            
            

            def run(self):
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.media.image.SpriteSplitterUtil import SpriteSplitterUtil
                logUtil = LogUtil.getInstance()
                try:
                    spriteSplitterUtil = SpriteSplitterUtil.getInstance()
                    spriteType = _java_listener_owner.spriteTypeJComboBox.getSelectedItem()
                    totalFrames = int(_java_listener_owner.totalFramesJComboBox.getSelectedItem())
                    totalAnimations = int(_java_listener_owner.totalAnimationsJComboBox.getSelectedItem())
                    widthReduction = int(_java_listener_owner.widthReductionTextField.getText())
                    heightReduction = int(_java_listener_owner.heightReductionTextField.getText())
                    increaseWidth = int(_java_listener_owner.increaseWidthTextField.getText())
                    increaseHeight = int(_java_listener_owner.increaseHeightTextField.getText())
                    spriteSplitterUtil.process(_java_listener_owner.getImageProcessorInput(), totalFrames, totalAnimations, widthReduction, heightReduction, increaseWidth, increaseHeight, spriteType, _java_listener_owner)
                except Exception as e:
                    logUtil.put(_java_listener_owner.commonStrings.EXCEPTION, self, _java_listener_owner.commonStrings.RUN, e)
        _JavaListenerN66637()
            .start()
    

    def initComponents(self):
        from ab.org.allbinary.media.image.SpriteSplitterUtil import SpriteSplitterUtil
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.writeOverOriginalJCheckBox = JCheckBox()
        self.widthReductionTextField = JTextField()
        self.jLabel5 = JLabel()
        _java_listener_owner = self
        class _JavaListenerN67613(JPanel):
            
            

            @java_hints(graphics="Graphics")
            def paint(self, graphics):
                if _java_listener_owner.result is not None:
                    graphics.drawImage(_java_listener_owner.result, 0, 0, _java_listener_owner.result.getWidth(None), _java_listener_owner.result.getHeight(None), None)
        self.jPanel1 = _JavaListenerN67613()
            
        self.jLabel4 = JLabel()
        self.jLabel6 = JLabel()
        self.heightReductionTextField = JTextField()
        self.generateJButton = JButton()
        self.jPanel2 = JPanel()
        self.jLabel1 = JLabel()
        self.totalFramesJComboBox = JComboBox()
        size = 70
        animationStringArray2 = [None] * (((((size - 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        for index in range(1, size):
            animationStringArray2[index - 1] = java_str(index)
        self.totalFramesJComboBox.setModel(DefaultComboBoxModel(animationStringArray2))
        self.jLabel2 = JLabel()
        self.totalAnimationsJComboBox = JComboBox()
        animationStringArray = [None] * (((((size - 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        for index in range(1, size):
            animationStringArray[index - 1] = java_str(index)
        self.totalAnimationsJComboBox.setModel(DefaultComboBoxModel(animationStringArray))
        self.jLabel3 = JLabel()
        self.spriteTypeJComboBox = JComboBox()
        self.spriteTypeJComboBox.setModel(DefaultComboBoxModel([SpriteSplitterUtil.getInstance().DIRECTIONAL_ANIMATIONS, SpriteSplitterUtil.getInstance().HORIZONTAL_ANIMATIONS, SpriteSplitterUtil.getInstance().HORIZONTAL_SPRITE]))
        self.jLabel7 = JLabel()
        self.increaseWidthTextField = JTextField()
        self.jLabel8 = JLabel()
        self.increaseHeightTextField = JTextField()
        self.writeOverOriginalJCheckBox.setText("Write Over Original")
        _java_listener_owner = self
        class _JavaListenerN69064(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "writeOverOriginalJCheckBoxActionPerformed") else _java_listener_owner).writeOverOriginalJCheckBoxActionPerformed(evt)
        self.writeOverOriginalJCheckBox.addActionListener(_JavaListenerN69064()
            )
        self.widthReductionTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        _java_listener_owner = self
        class _JavaListenerN69223(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "widthReductionTextFieldActionPerformed") else _java_listener_owner).widthReductionTextFieldActionPerformed(evt)
        self.widthReductionTextField.addActionListener(_JavaListenerN69223()
            )
        self.jLabel5.setText("Less Width:")
        self.jLabel4.setText("Results:")
        jPanel1Layout = GroupLayout(self.jPanel1)
        self.jPanel1.setLayout(jPanel1Layout)
        jPanel1Layout.setHorizontalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel1Layout.createSequentialGroup().addComponent(self.jLabel4).addGap(0, 0, 32767)))
        jPanel1Layout.setVerticalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel1Layout.createSequentialGroup().addComponent(self.jLabel4).addGap(0, 184, 32767)))
        self.jLabel6.setText("Less Height:")
        self.heightReductionTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        self.generateJButton.setText("Generate")
        _java_listener_owner = self
        class _JavaListenerN69883(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "generateJButtonActionPerformed") else _java_listener_owner).generateJButtonActionPerformed(evt)
        self.generateJButton.addActionListener(_JavaListenerN69883()
            )
        self.jLabel1.setText("Row Total:")
        self.totalFramesJComboBox.setSelectedIndex(1)
        _java_listener_owner = self
        class _JavaListenerN70052(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "totalFramesJComboBoxActionPerformed") else _java_listener_owner).totalFramesJComboBoxActionPerformed(evt)
        self.totalFramesJComboBox.addActionListener(_JavaListenerN70052()
            )
        self.jLabel2.setText("Column Total :")
        self.totalAnimationsJComboBox.setSelectedIndex(3)
        _java_listener_owner = self
        class _JavaListenerN70221(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "totalAnimationsJComboBoxActionPerformed") else _java_listener_owner).totalAnimationsJComboBoxActionPerformed(evt)
        self.totalAnimationsJComboBox.addActionListener(_JavaListenerN70221()
            )
        self.jLabel3.setText("Type:")
        _java_listener_owner = self
        class _JavaListenerN70360(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "spriteTypeJComboBoxActionPerformed") else _java_listener_owner).spriteTypeJComboBoxActionPerformed(evt)
        self.spriteTypeJComboBox.addActionListener(_JavaListenerN70360()
            )
        jPanel2Layout = GroupLayout(self.jPanel2)
        self.jPanel2.setLayout(jPanel2Layout)
        jPanel2Layout.setHorizontalGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(GroupLayout.Alignment.TRAILING, jPanel2Layout.createSequentialGroup().addContainerGap().addComponent(self.jLabel1).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.totalFramesJComboBox, GroupLayout.PREFERRED_SIZE, 48, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel2).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.totalAnimationsJComboBox, GroupLayout.PREFERRED_SIZE, 39, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel3).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.spriteTypeJComboBox, GroupLayout.PREFERRED_SIZE, 172, GroupLayout.PREFERRED_SIZE).addContainerGap(GroupLayout.DEFAULT_SIZE, 32767)))
        jPanel2Layout.setVerticalGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel2Layout.createSequentialGroup().addContainerGap(GroupLayout.DEFAULT_SIZE, 32767).addGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel1).addComponent(self.totalFramesJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addComponent(self.jLabel2).addComponent(self.totalAnimationsJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addComponent(self.jLabel3).addComponent(self.spriteTypeJComboBox, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE))))
        self.jLabel7.setText("More Width:")
        self.increaseWidthTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        _java_listener_owner = self
        class _JavaListenerN71649(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "increaseWidthTextFieldActionPerformed") else _java_listener_owner).increaseWidthTextFieldActionPerformed(evt)
        self.increaseWidthTextField.addActionListener(_JavaListenerN71649()
            )
        self.jLabel8.setText("More Height:")
        self.increaseHeightTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jPanel2, GroupLayout.PREFERRED_SIZE, 415, 32767).addGap(78, 78, 78)).addGroup(layout.createSequentialGroup().addContainerGap().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addGroup(layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.writeOverOriginalJCheckBox).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.generateJButton)).addGroup(layout.createSequentialGroup().addComponent(self.jLabel5).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.widthReductionTextField, GroupLayout.PREFERRED_SIZE, 41, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel6).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.heightReductionTextField, GroupLayout.PREFERRED_SIZE, 46, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel7).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.increaseWidthTextField, GroupLayout.PREFERRED_SIZE, 41, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel8).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.increaseHeightTextField, GroupLayout.PREFERRED_SIZE, 46, GroupLayout.PREFERRED_SIZE))).addGap(0, 0, 32767))).addContainerGap()))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jPanel2, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel7).addComponent(self.increaseWidthTextField, GroupLayout.PREFERRED_SIZE, 22, GroupLayout.PREFERRED_SIZE).addComponent(self.jLabel8).addComponent(self.increaseHeightTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel5).addComponent(self.widthReductionTextField, GroupLayout.PREFERRED_SIZE, 22, GroupLayout.PREFERRED_SIZE).addComponent(self.jLabel6).addComponent(self.heightReductionTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE))).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.writeOverOriginalJCheckBox).addComponent(self.generateJButton)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767)))
    

    @java_hints(evt="ActionEvent")
    def writeOverOriginalJCheckBoxActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def generateJButtonActionPerformed(self, evt):
        self.process()
    

    @java_hints(evt="ActionEvent")
    def spriteTypeJComboBoxActionPerformed(self, evt):
        from ab.org.allbinary.media.image.SpriteSplitterUtil import SpriteSplitterUtil
        spriteSplitterUtil = SpriteSplitterUtil.getInstance()
        self.jLabel1.setText(spriteSplitterUtil.ANIMATIONS_LABELS[self.spriteTypeJComboBox.getSelectedIndex()])
        self.jLabel2.setText(spriteSplitterUtil.ANIMATIONS_LABELS[self.spriteTypeJComboBox.getSelectedIndex() + 1])
    

    @java_hints(evt="ActionEvent")
    def totalAnimationsJComboBoxActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def totalFramesJComboBoxActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def widthReductionTextFieldActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def increaseWidthTextFieldActionPerformed(self, evt):
        pass
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
    

    # throws IOException
    @java_hints(generatedBufferedImage="BufferedImage", name="str", index="int")
    def visit(self, generatedBufferedImage, name, index):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(self.commonStrings.VISIT, self, self.commonStrings.VISIT)
        self.result = generatedBufferedImage
        self.getParent().repaint()
        file = self.imageProcessorInput.getFiles()[index]
        if not (java_predicate(self.writeOverOriginalJCheckBox, "isSelected")):
            filePath = file.getAbsolutePath()
            extensionIndex = filePath.find(self.imageStrings.PNG_EXTENSION)
            filePath = unicode(StringMaker().append(java_substring(filePath, 0, extensionIndex)).append(self.commonSeps.UNDERSCORE).append(name).append(self.imageStrings.PNG_EXTENSION))
            file = File(filePath)
        isWritten = ImageIO.write(self.result, self.imageStrings.PNG, file)
        self.logUtil.putF(unicode(StringMaker().append("File: ").append(StringUtil.getInstance().toString(file)).append(" Wrote: ").appendboolean(isWritten)), self, self.commonStrings.RUN)
# from java.awt.Graphics import Graphics
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from java.io.File import File
# from java.io.IOException import IOException
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageStrings import ImageStrings
# from org.allbinary.media.image.SpriteSplitterUtil import SpriteSplitterUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JCheckBox import JCheckBox
# from javax.swing.JComboBox import JComboBox
# from javax.swing.JLabel import JLabel
# from javax.swing.JTextField import JTextField
# from javax.swing.LayoutStyle import LayoutStyle


